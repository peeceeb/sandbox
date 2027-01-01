from functools import wraps

def authenticate(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        print("Checking access")
        result = None
        
        current_user=args[0]
        if current_user["is_authenticated"]==True:
            print("Access Granted")
            result=func(*args,**kwargs)
        
        else:
            print("Access Denied")

            raise PermissionError("User is not authenticated")

        return result
    return wrapper



user = {
    "name": "Rahul",
    "is_authenticated": False
}

@authenticate
def view_report(user):
    return "Confidential report accessed"

print(view_report(user))

