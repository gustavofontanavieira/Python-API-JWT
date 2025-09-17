import jwt

class loginJWT():
    
    def createAcessToken(user):
        try:
            jwt.encode({
                'exp': 300000,
                'user': user
            }, 'secret', algorithm='HS256')
        except Exception as e:
            print(e)
            return e
    
    def validateAcessToken(token):
        try:
            data = jwt.decode(token, 'secret', algorithms=['HS256'])
            return data
        except Exception as e:
            return e