"""Application handlers for ViewportShadowSyncA2 (live sync)."""
import bpy
from bpy.app.handlers import persistent

from . import sync

# Same-pass re-entrancy guard; the epsilon check in sync.sync_scene is what
# actually terminates the write -> depsgraph update chain.
_in_sync = False


@persistent
def _on_depsgraph_update(scene, depsgraph=None):
    global _in_sync
    if _in_sync or scene is None:
        return
    settings = getattr(scene, "viewport_shadow_sync_a2", None)
    if settings is None or not settings.live_sync or settings.target_light is None:
        return
    _in_sync = True
    try:
        sync.sync_scene(scene)
    finally:
        _in_sync = False


# frame_change_post covers animated lights during playback / scrubbing, which
# does not fire depsgraph_update_post.
_HANDLER_LISTS = (
    bpy.app.handlers.depsgraph_update_post,
    bpy.app.handlers.frame_change_post,
)


def register():
    for hlist in _HANDLER_LISTS:
        if _on_depsgraph_update not in hlist:
            hlist.append(_on_depsgraph_update)


def unregister():
    for hlist in _HANDLER_LISTS:
        if _on_depsgraph_update in hlist:
            hlist.remove(_on_depsgraph_update)
