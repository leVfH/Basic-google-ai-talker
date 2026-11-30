from google import genai

print("free ai talk")           
print("!!!Use your own API_KEY to start talking!!!")

client=genai.Client(api_key="")
chat=client.chats.create(model="gemini-3.5-flash") 
G1=chat.send_message("how are you")

print("AI:",G1.text  )
