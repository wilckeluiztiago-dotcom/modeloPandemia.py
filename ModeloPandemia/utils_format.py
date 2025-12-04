from config import FLOAT_FORMAT

def format_float(value):
    """
    Formata um número float com a precisão definida globalmente (8 dígitos).
    """
    try:
        return FLOAT_FORMAT.format(value)
    except (ValueError, TypeError):
        return str(value)

def format_list(values):
    """
    Formata uma lista de floats.
    """
    return [format_float(v) for v in values]
