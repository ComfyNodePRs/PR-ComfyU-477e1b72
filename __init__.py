WEB_DIRECTORY = "./web"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY", ]

from .NodeBasic.C_viewIO import QweLoadImageBatch

NODE_CLASS_MAPPINGS = {
    "qwe-loadimagebath": QweLoadImageBatch,
}

NODE_DISPLAY_NAME_MAPPINGS = {
}
