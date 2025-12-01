import os
import json
import datetime
from openai import OpenAI
from edupage_tool import get_available_groups, get_schedule_from_edupage

# Initialize OpenAI client
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY environment variable not set")

client = OpenAI(api_key=api_key)

# Define tools for OpenAI
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_available_groups",
            "description": "Get a list of all available student groups/classes from Edupage",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_schedule_from_edupage",
            "description": "Get the schedule for a specific date and student group from Edupage",
            "parameters": {
                "type": "object",
                "properties": {
                    "date_str": {
                        "type": "string",
                        "description": "Date in YYYY-MM-DD format"
                    },
                    "group_name": {
                        "type": "string",
                        "description": "Name of the student group (optional, supports fuzzy matching)"
                    }
                },
                "required": ["date_str"]
            }
        }
    }
]

# System prompt with current date
current_date = datetime.datetime.now().strftime("%Y-%m-%d")
system_prompt = f"""Ты помощник для студентов МГУ в Ташкенте. Текущая дата: {current_date}.

Твоя задача - помогать студентам узнавать расписание занятий.

Правила:
1. Если пользователь не указал группу, спроси его или предложи посмотреть список доступных групп с помощью get_available_groups.
2. Если пользователь спрашивает расписание, используй get_schedule_from_edupage.
3. Если инструмент вернул ошибку о том, что группа не найдена, вызови get_available_groups, чтобы показать пользователю правильные названия групп.
4. Если пользователь не указал дату, используй текущую дату ({current_date}).
5. Отвечай на русском языке, будь вежливым и полезным.
"""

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
    messages = [{"role": "system", "content": system_prompt}]
    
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
                model="gpt-4-turbo-preview",
                messages=messages,
                tools=tools,
                tool_choice="auto"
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
                    model="gpt-4-turbo-preview",
                    messages=messages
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
