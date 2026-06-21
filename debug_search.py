from mailer.subscribers import SubscriberManager
import json

m = SubscriberManager(db_path=':memory:')
m.add('john@example.com','John Doe')
m.add('jane@example.com','Jane Smith')
m.add('bob@example.com','Bob Johnson')
print('All:', json.dumps(m.list_all()))
print("Search 'John':", json.dumps(m.search_by_name('John')))
