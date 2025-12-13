from database.db import DB

users = DB('users')

def existByUserName(username):
    """
    input: username
    
    output: True if username is exist in user_id name key else False
    """
    us = users.getAll()
    for user in us:
        if users[str(user)]['name'] == str(username):
            return True

def existByUserId(user_id):
    """
    input: user_id
    
    output: True if user_id is exist in users data else Flase
    """
    us = users.getAll()
    for user in us:
        if user == str(user_id):
            return True

def addUser(user_id,username,inventory={}):
    """
    input: user_id & username & inventory
    
    we don't need to input inventory in default but we can make it custom, For example:
    
    inventory = {
        "cart_id" : 1,
        "cart_id" : 4 
    } # cart_id : cart anount
    
    output: void
    """
    user_data = {
        'username':username,
        'inventory':inventory
    }
    users.setKey(user_id,user_data)
    
def removeUser(user_id):
    """
    input: user_id
    
    output: void
    """
    users.removeKey(user_id)

def getUserByUserName(username):
    """
    input: username
    
    return user data by username
    
    output: user data
    """
    us = getUsers()
    for user in us:
        if us[str(user)]['username'] == username:
            return {
                'id': user,
                'username': username,
                'inventory': us[str(user)]['inventory']
            }

def getUserByUserId(user_id):
    """
    input: user_id
    
    return user data by user_id
    
    output: user data
    """
    us = getUsers()
    for user in us:
        if str(user) == str(user_id):
            return {
                'id': user_id,
                'username': us[str(user)]['username'],
                'inventory': us[str(user)]['inventory']
            }

def getUsersUserId():
    """
    input: Nothing
    
    output: users user_id
    """
    usids = []
    for c in getUsers():
        usids.append(c)
    return usids

def getUsersUserName():
    """
    input: Nothing
    
    output: usernames
    """
    us = getUsers()
    usnames = []
    for c in us:
        usnames.append(us[str(c)]['name'])
    return usnames

def getUsersInventory():
    """
    input: Nothing
    
    output: users inventory
    """
    us = getUsers()
    usinventories = []
    for user in us:
        usinventories.append(us[str(user)]['inventory'])
    return usinventories
    
def getUsers():
    """
    input: Nothing
    
    output: users
    """
    return users.getAll()

def existCartInUserInventory(cart,user_id):
    """
    input: cart data & user_id
    
    output: True if cart id is exist in user inventory
    """
    return bool(cart['id'] in getUserInventoryCarts(user_id))

def plusCartFromUserInventory(cart,user_id):
    """
    input: cart data & user_id
    
    output: void
    """
    users.setNested([user_id,'inventory',cart['id']],int(getUserInventoryCartCount(cart,user_id))+1)

def addCartIntoUserInventory(cart,user_id):
    """
    input: cart data & user_id
    
    output: void
    """ 
    users.setNested([user_id,'inventory',cart['id']],1)

def recuceCartFromUserInventory(cart,user_id):
    """
    input: cart data & user_id
    
    output: void
    """
    users.setNested([user_id,'inventory',cart['id']],int(getUserInventoryCartCount(cart,user_id))-1)

def removeCartIntoUserInventory(cart,user_id):
    """
    input: cart data & user_id
    
    output: void
    """
    users.removeNested([user_id,'inventory'],cart['id'])

def getUserInventoryCartCount(cart,user_id):
    """
    input: cart data & user_id
    
    output: count of cart in user inventory
    """
    return len(getUserInventoryCarts(user_id)[cart['id']])
    
def getUserInventoryCarts(user_id):
    """
    input: user_id
    
    output: carts in user inventory
    """
    return getUserByUserId(user_id)['inventory']