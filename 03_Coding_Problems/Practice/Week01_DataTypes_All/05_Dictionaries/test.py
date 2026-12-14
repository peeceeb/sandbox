orders = {
    "order101": {"customer": "Rahul", "status": "Delivered"},
    "order102": {"customer": "Amit", "status": "Pending"},
    "order103": {"customer": "Priya", "status": "Delivered"},
    "order104": {"customer": "Neha", "status": "Cancelled"},
    "order105": {"customer": "Raj", "status": "Pending"},
    "order106": {"customer": "Kiran", "status": "Delivered"},
}

expected_output={
    "Delivered": 3,
    "Pending": 2,
    "Cancelled": 1
}

# def count_order_status(orders):
#     result={}
#     for orderid, details in orders.items():
#         status=details["status"]


#         if status not in result and status in ("Delivered","Pending","Cancelled"):
#             result[status]=0

#         if status == "Delivered":
#             result[status]+=1
#         elif status == "Pending":
#             result[status]+=1
#         elif status == "Cancelled":
#             result[status]+=1
#         else:
#             result["Others"]=None
#     return result

# print(count_order_status(orders))


def count_order_status(orders):
    result={}
    for orderid, details in orders.items():
        status=details["status"]


        if status not in result:
            result[status]=0

        result[status]+=1

    return result

print(count_order_status(orders))