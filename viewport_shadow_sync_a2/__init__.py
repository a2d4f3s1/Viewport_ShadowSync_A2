"""ViewportShadowSyncA2.

Sync a designated light object's orientation into the Workbench (solid mode)
viewport shadow settings (scene.display.light_direction) while Live Sync is
enabled. Toggling Live Sync on also syncs once immediately, so a quick
on -> off works as a one-shot sync.
"""
from . import preferences, properties, panels, handlers


def register():
    preferences.register()
    properties.register()
    panels.register()
    handlers.register()


def unregister():
    handlers.unregister()
    panels.unregister()
    properties.unregister()
    preferences.unregister()
