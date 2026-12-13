
from modules.recipient_management import add_recipient, get_all_recipients

# Add a sample recipient
add_recipient(
    "Helping Hands NGO",
    "NGO",
    "Vegetables",
    30,
    "Ernakulam",
    9.9816,
    76.2999,
    "Available"
)

# Retrieve all recipients
recipients = get_all_recipients()

print("\nRegistered Recipients:")

for recipient in recipients:
    print(dict(recipient))
