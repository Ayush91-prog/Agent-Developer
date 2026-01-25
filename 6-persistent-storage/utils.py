from google.genai import types
import json


# ANSI color codes for terminal output
class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"

    # Foreground colors
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    # Background colors
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"


def safe_convert(obj):
    """Safely convert objects to JSON-serializable format."""
    if isinstance(obj, bytes):
        return obj.decode('utf-8', errors='replace')
    elif isinstance(obj, dict):
        return {k: safe_convert(v) for k, v in obj.items()}
    elif isinstance(obj, (list, tuple)):
        return [safe_convert(item) for item in obj]
    else:
        return obj


def display_state(
    session_service, app_name, user_id, session_id, label="Current State"
):
    """Display the current session state in a formatted way."""
    try:
        session = session_service.get_session(
            app_name=app_name, user_id=user_id, session_id=session_id
        )

        # Format the output with clear sections
        print(f"\n{'-' * 10} {label} {'-' * 10}")

        # Handle the user name
        user_name = session.state.get("user_name", "Unknown")
        print(f"👤 User: {user_name}")

        # Handle reminders
        reminders = session.state.get("reminders", [])
        if reminders:
            print("📝 Reminders:")
            for idx, reminder in enumerate(reminders, 1):
                print(f"  {idx}. {reminder}")
        else:
            print("📝 Reminders: None")

        print("-" * (22 + len(label)))
    except Exception as e:
        print(f"Error displaying state: {e}")


async def process_agent_response(event):
    """Process and display agent response events."""
    # Log basic event info
    print(f"Event ID: {event.id}, Author: {event.author}")

    # Check for specific parts first
    if event.content and event.content.parts:
        for part in event.content.parts:
            try:
                # Handle function calls
                if hasattr(part, "function_call") and part.function_call:
                    func_name = part.function_call.name
                    # Safely convert arguments
                    func_args = {}
                    if part.function_call.args:
                        for key, value in part.function_call.args.items():
                            func_args[key] = safe_convert(value)
                    print(f"  🔧 Function Call: {func_name}")
                    print(f"  📋 Arguments: {func_args}")
                
                elif hasattr(part, "executable_code") and part.executable_code:
                    print(f"  💻 Executable Code:\n```python\n{part.executable_code.code}\n```")
                
                elif hasattr(part, "code_execution_result") and part.code_execution_result:
                    outcome = part.code_execution_result.outcome
                    output = safe_convert(part.code_execution_result.output)
                    print(f"  ✓ Code Execution: {outcome}")
                    if output:
                        print(f"    Output: {output}")
                
                elif hasattr(part, "function_response") and part.function_response:
                    func_name = part.function_response.name
                    response_data = safe_convert(part.function_response.response)
                    print(f"  ✅ Function Response from '{func_name}': {response_data}")
                
                elif hasattr(part, "tool_response") and part.tool_response:
                    output = safe_convert(part.tool_response.output)
                    print(f"  🔨 Tool Response: {output}")
                
                elif hasattr(part, "text") and part.text and not part.text.isspace():
                    print(f"  💬 Text: '{part.text.strip()}'")
            
            except Exception as part_error:
                print(f"  ⚠️  Error processing part: {part_error}")
                continue

    # Check for final response
    final_response = None
    if event.is_final_response():
        try:
            if event.content and event.content.parts:
                texts = [
                    p.text.strip()
                    for p in event.content.parts
                    if hasattr(p, "text") and p.text and not p.text.isspace()
                ]
                if texts:
                    final_response = "\n".join(texts)
                    print(f"\n{Colors.BG_BLUE}{Colors.WHITE}{Colors.BOLD}╔══ AGENT RESPONSE ═════════════════════════════════════════{Colors.RESET}")
                    print(f"{Colors.CYAN}{Colors.BOLD}{final_response}{Colors.RESET}")
                    print(f"{Colors.BG_BLUE}{Colors.WHITE}{Colors.BOLD}╚═════════════════════════════════════════════════════════════{Colors.RESET}\n")
                else:
                    print(f"\n{Colors.YELLOW}[Agent completed action - no text response]{Colors.RESET}\n")
        except Exception as final_error:
            print(f"{Colors.RED}Error processing final response: {final_error}{Colors.RESET}")

    return final_response


async def call_agent_async(runner, user_id, session_id, query):
    """Call the agent asynchronously with the user's query."""
    content = types.Content(role="user", parts=[types.Part(text=query)])
    print(f"\n{Colors.BG_GREEN}{Colors.BLACK}{Colors.BOLD}--- Running Query: {query} ---{Colors.RESET}")
    final_response_text = None

    # Display state before processing
    display_state(
        runner.session_service,
        runner.app_name,
        user_id,
        session_id,
        "State BEFORE processing",
    )

    try:
        async for event in runner.run_async(
            user_id=user_id, session_id=session_id, new_message=content
        ):
            # Process each event and get the final response if available
            response = await process_agent_response(event)
            if response:
                final_response_text = response
    except Exception as e:
        print(f"\n{Colors.BG_RED}{Colors.WHITE}{Colors.BOLD}❌ ERROR DURING AGENT CALL ❌{Colors.RESET}")
        print(f"{Colors.RED}{str(e)}{Colors.RESET}\n")
        import traceback
        print(f"{Colors.YELLOW}Full traceback:{Colors.RESET}")
        traceback.print_exc()

    # Display state after processing the message
    display_state(
        runner.session_service,
        runner.app_name,
        user_id,
        session_id,
        "State AFTER processing",
    )

    return final_response_text