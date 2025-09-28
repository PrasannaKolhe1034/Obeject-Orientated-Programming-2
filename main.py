class fruit:

    def __init__(self):
     print('Apple created')
    def __del__(self):
     print('Destructor called, Apple deleted')
ob= fruit()
del(ob)     