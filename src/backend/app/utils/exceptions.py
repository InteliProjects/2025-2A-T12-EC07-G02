class UserAlreadyExistsError(Exception):
#Lançada quando se tenta criar um usuário com um e-mail que já existe.
    pass

class RoleNotFoundError(Exception):
#Lançada quando a role especificada para um novo usuário não é encontrada.
    pass

class InvalidCredentialsError(Exception):
#Lançada quando a autenticação de um usuário falha (e-mail ou senha incorretos).
    pass

class RoleAlreadyExistsError(Exception):
#Lançada quando a role especificada já foi criada
    pass

class MachineNotFoundError(Exception):
    pass

class MaintenanceNotFoundError(Exception):
    pass

class ModelNotFoundError(Exception):
    pass
  
class DailyTimeNotFoundError(Exception):
    pass

class ModelNotFoundError(Exception):
    pass

class PredictionMadeNotFoundError(Exception):
    pass
