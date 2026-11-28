
from email_agent import EmailAssistant


agent = EmailAssistant()

print("================================")
print("     AI EMAIL ASSISTANT")
print("================================")

purpose = input("\nWhat is the purpose of your email? ")

recipient = input("\nWho is the recipient? ")

tone = input("\nEnter email tone (Professional/Formal/Friendly): ")

points = input("\nEnter important points to include: ")


result = agent.generate_email(
    purpose,
    recipient,
    tone,
    points
)

print("\n================================")
print("       GENERATED EMAIL")
print("================================\n")

print(result)
