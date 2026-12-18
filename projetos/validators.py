from django.core.exceptions import ValidationError
from django.core.validators import MaxLengthValidator

def validar_minimo_palavras(value):
    palavras = value.split()
    if len(palavras) < 3:
        raise ValidationError('Mensagem do Sistema: O campo deve conter pelo menos 3 palavras.')

def valida_titulo(value):
    if len(value) > 10:
        raise MaxLengthValidator('Mensagem do Sistema: O titulo deve conter no máximo 10 caracteres.') 
    
def valida_resumo(value): 
    if len(value) > 20:
        raise ValidationError('Mensagem do Sistema: O resumo deve ter pelo menos  20 palavras (foram informadas %(value)s) no máxim caracteres.')
    
def valida_matricula(value):
    if len(value) != 14:
        raise ValidationError('Mensagem do Sistema: A matrícula deve conter exatamente 14 caracteres.')
    

def valida_tamanho_arquivo(value):
    max_size = 10 * 1024 * 1024
    if value.size > max_size:
        raise ValidationError('Mensagem do Sistema: O tamanho do arquivo não pode exceder 10MB.')
    