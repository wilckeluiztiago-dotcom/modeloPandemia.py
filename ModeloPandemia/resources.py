import os

class Resources:
    """
    Gerenciamento de recursos (imagens, ícones).
    """
    # Placeholder para caminhos de imagens se necessário
    ICON_PATH = "resources/icon.png"
    
    @staticmethod
    def get_path(resource_name):
        return os.path.join("resources", resource_name)
