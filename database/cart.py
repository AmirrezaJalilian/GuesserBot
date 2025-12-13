from database.db import DB

carts = DB('carts')

def existCartByName(cart_name):
    """
    input: cart name
    
    output: True if cart name is exist is cart database
    """
    cs = carts.getAll()
    for c in cs:
        if cs[str(c)]['name'] == str(cart_name):
            return True

def existCartById(cart_id):
    """
    input: cart_id
    
    output: True if cart id is exist is cart database
    """
    cs = carts.getAll()
    for c in cs:
        if c == str(cart_id):
            return True

def addCart(name,image_url,data=None):
    """
    input: cart name & image_url
    
    output: void
    """
    cart = {
        'name':name,
        'image_url':image_url
    }
    carts.setKey(str(DB.generateID()),cart)
    
def removeCart(cart_id):
    if not existCartById(cart_id):
        return False
    carts.removeKey(cart_id)
    return True 

def getCartByName(cart_name):
    """
    input: cart name
    
    output: cart data
    """
    cs = carts.getAll()
    for c in cs:
        if cs[str(c)]['name'] == cart_name:
            return {
                'id': c,
                'name': cs[str(c)]['name'],
                'image_url': cs[str(c)]['image_url']
            }
    return False

def getCartById(cart_id):
    """
    input: cart_id
    
    output: cart data
    """
    cs = carts.getAll()
    for c in cs:
        if str(c) == cart_id:
            return {
                'id': cart_id,
                'name': cs[str(c)]['name'],
                'image_url': cs[str(c)]['image_url']
            }
    return False

def getCartsId():
    """
    input: Nothing
    
    output: all id carts in carts database
    """
    cs = carts.getAll()
    csids = []
    for c in cs:
        csids.append(c)
    return csids

def getCartsName():
    """
    input: Nothing
    
    output: all name carts in carts database
    """
    cs = carts.getAll()
    csnames = []
    for c in cs:
        csnames.append(cs[str(c)]['name'])
    return csnames

def getCartsImageUrl():
    """
    input: Nothing
    
    output: all image_url carts in carts database
    """
    cs = carts.getAll()
    csimages = []
    for c in cs:
        csimages.append(cs[str(c)]['image_url'])
    return csimages
    
def getCarts():
    """
    input: Nothing
    
    output: all carts in carts database
    """
    return carts.getAll()
