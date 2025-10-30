import re
from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

class BankingChatBot:
    def __init__(self):
        # Initialize chatbot (no random corpus)
        self.bot = ChatBot(
            'BankingBot',
            storage_adapter='chatterbot.storage.SQLStorageAdapter',
            logic_adapters=[
                'chatterbot.logic.BestMatch'
            ],
            read_only=True
        )

        # Train only on small, relevant data (no random chatter)
        trainer = ListTrainer(self.bot)
        trainer.train([
            "Hello", "Hello! I am your banking assistant. How can I help you today?",
            "Hi", "Hi there! How can I assist with your banking needs?",
            "How are you?", "I'm doing great, thank you! How can I help you today?",
            "Bye", "Goodbye! Have a great day!",
            "Thanks", "You're welcome!",
        ])

        # Mock balance (can later connect to real database)
        self.user_balance = 1000

    def get_balance(self):
        return self.user_balance

    def deposit(self, amount):
        self.user_balance += amount
        return f"Successfully deposited {amount}. Your new balance is {self.user_balance}."

    def withdraw(self, amount):
        if self.user_balance >= amount:
            self.user_balance -= amount
            return f"Successfully withdrew {amount}. Your new balance is {self.user_balance}."
        else:
            return "Insufficient funds for this transaction."

    def chat(self, user_input):
        user_input = user_input.lower()

        # Extract number from text (handles "1000 rupees", "deposit 500", etc.)
        numbers = re.findall(r'\d+(?:\.\d+)?', user_input)
        amount = float(numbers[0]) if numbers else None

        # Recognize banking-related keywords
        if "balance" in user_input:
            return f"Your current balance is {self.get_balance()}."
        elif "deposit" in user_input:
            if amount:
                return self.deposit(amount)
            else:
                return "Please specify a valid deposit amount."
        elif any(word in user_input for word in ["withdraw", "transact", "transfer", "send", "pay"]):
            if amount:
                return self.withdraw(amount)
            else:
                return "Please specify a valid transaction amount."
        else:
            # Fallback for unrelated questions
            response = self.bot.get_response(user_input)
            if response.confidence < 0.5:
                return "I'm sorry, I can only help with banking-related queries like balance, deposit, or withdraw."
            return str(response)


if __name__ == "__main__":
    chatbot = BankingChatBot()
    print("Hello! I am your banking assistant. How can I help you today?")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        print(f"BankingBot: {chatbot.chat(user_input)}")
