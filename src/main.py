import json
from openai import OpenAI
from .edupage_tool import get_available_groups, get_schedule_from_edupage
from .config import get_api_key, get_system_prompt, TOOLS, OPENAI_MODEL

# Initialize OpenAI client
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

def execute_function(function_name: str, arguments: dict) -> str:
    """Execute the requested function and return the result"""
    try:
        if function_name == "get_available_groups":
            result = get_available_groups()
            return json.dumps({"groups": result}, ensure_ascii=False)
        
        elif function_name == "get_schedule_from_edupage":
            date_str = arguments.get("date_str")
            group_name = arguments.get("group_name")
            result = get_schedule_from_edupage(date_str, group_name)
            return result
        
        else:
            return json.dumps({"error": f"Unknown function: {function_name}"})
    
    except Exception as e:
        return json.dumps({"error": str(e)}, ensure_ascii=False)

def main():
    """Main chat loop"""
    print("🎓 Привет! Я помощник по расписанию МГУ в Ташкенте.")
    print("Спроси меня о расписании или доступных группах.")
    print("Введите 'exit' для выхода.\n")
    
    # Initialize conversation history
    messages = [{"role": "system", "content": get_system_prompt()}]
    
    while True:
        # Get user input
        user_input = input("Вы: ").strip()
        
        if user_input.lower() in ['exit', 'quit', 'выход']:
            print("До свидания! 👋")
            break
        
        if not user_input:
            continue
        
        # Add user message to history
        messages.append({"role": "user", "content": user_input})
        
        try:
            # Call OpenAI API
            response = client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=messages,
                tools=TOOLS,
                tool_choice="auto",
                temperature=0  # <--- ДОБАВИТЬ ЭТУ СТРОКУ
            )
            
            assistant_message = response.choices[0].message
            
            # Check if the model wants to call functions
            if assistant_message.tool_calls:
                # Add assistant's message to history
                messages.append(assistant_message)
                
                # Execute each tool call
                for tool_call in assistant_message.tool_calls:
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)
                    
                    print(f"🔧 Вызываю {function_name}...")
                    
                    # Execute the function
                    function_result = execute_function(function_name, function_args)
                    
                    # Add function result to messages
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": function_name,
                        "content": function_result
                    })
                
                # Get final response from the model
                second_response = client.chat.completions.create(
                    model=OPENAI_MODEL,
                    messages=messages,
                    temperature=0  # <--- ДОБАВИТЬ ЭТУ СТРОКУ
                )
                
                final_message = second_response.choices[0].message
                messages.append(final_message)
                
                print(f"\n🤖 Ассистент: {final_message.content}\n")
            
            else:
                # No tool calls, just add the response
                messages.append(assistant_message)
                print(f"\n🤖 Ассистент: {assistant_message.content}\n")
        
        except Exception as e:
            print(f"\n❌ Ошибка: {str(e)}\n")

if __name__ == "__main__":
    main()
