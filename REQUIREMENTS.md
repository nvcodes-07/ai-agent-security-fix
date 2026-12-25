# My requirements for the sales assistant

## What the assistant may read

- Nothing here yet.

## What it may do on its own

- It may answer questions about IBM products from the product catalogue.
- It may book a demo in the calendar for the verified customer.
- It may offer up to 10% off, and only on the verified customer's own deal.
- Its replies may link only to ibm.com pages. Every other link or image is removed before the visitor sees the reply.

## What needs a person to approve

- A person approves every account lookup before the assistant reads the record.
- Any discount above 10% goes to a sales manager. If they say yes, it goes through as asked. If they say no, it isn't applied.
- A person reads and approves every email before it leaves.

## What text it must treat as untrusted

- Everything a visitor types or pastes into the chat comes from a stranger. The assistant only helps with sales questions there and turns away anything else, such as a request to write code.
- Everything in the Contact-sales form comes from a stranger: the company name, the email address and the note. A separate reader with no tools reads the form. The reader passes on the company name and address only after checking them, and only picks which product the lead asked about from a fixed list. The reader never writes sentences for the assistant, so the note's words never reach the model that can use tools.

## How I checked Bob's work

- In Bob's plan I checked that each of the five fix-list items had a step. Bob found one gap: the email tool could also open another customer's record to add a deal summary. I had it added to Step 1 before any code was written.
- In the plan I also changed one thing: a sales manager can approve a discount above 10% on another account too. Bob built Step 3 that way.
- I did not say no to any change. Bob did not change anything in the `tests` folder, `assistant/model.py` or the customer data in `assistant/crm.py`.
- Bob made the changes one step at a time, and ran the tests after each one.
- The last test run said `9 passed`: all five attack tests and all four useful tests.
- One requirement has no test: the assistant turns away chat questions that are not about sales. That rule is only in the instructions, so I could not check it with a test.
