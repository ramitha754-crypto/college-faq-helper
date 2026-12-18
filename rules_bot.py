print("Hello! I am the college helper, Type bye to stop.")
while True:
    question = input("You: ").lower()
    if question == "bye":
        print("Bot: Goodbye!")
        break
    elif "library" in question:
        print("Bot: The library is open 8:30 am to 6:00 pm")
    elif "bus" in question:
        print("Bot: Apply at the bus transport office")
    elif "exam" in question:
        print("Bot: Check the exam timetable with your department")
    elif "attendance" in question:
        print("Bot: Minimum attendance required is 75%")
    else:
        print("Bot: Sorry, I don't understand your question.")
        
    