import tiktoken

enc = tiktoken.encoding_for_model("gpt-3.5-turbo")

#encode (text -> token ids)

x = enc.encode("HEllo World")
print(x)          

#decode  (token ids -> text)

y = enc.decode(x)
print(y)


















# @app.post("/AddExpense/")
# def add_expense(expense: Expense):

#     global current_id

#     expense_data = expense.dict()
#     expense_data["expense_id"] = current_id

#     expensetracker.append(expense_data)

#     current_id += 1

#     return {
#         "msg": "Expense added successfully",
#         "data": expense_data
#     }
