"""Scene-level properties for ViewportShadowSyncA2."""
import bpy
from bpy.props import BoolProperty, PointerProperty
from bpy.types import PropertyGroup

from . import sync


def _poll_light(self, obj):
    return obj.type == 'LIGHT'


def _on_live_sync_update(self, context):
    # Sync once immediately when the toggle turns on for instant feedback.
    if self.live_sync:
        sync.sync_scene(context.scene)


class VIEWPORTSHADOWSYNCA2_settings(PropertyGroup):
    target_light: PointerProperty(
        name="Target Light",
        description="Light object whose orientation drives the viewport shadow",
        type=bpy.types.Object,
        poll=_poll_light,
    )
    live_sync: BoolProperty(
        name="Live Sync",
        description="While enabled, keep the viewport shadow direction following the target light",
        default=False,
        update=_on_live_sync_update,
    )


classes = (
    VIEWPORTSHADOWSYNCA2_settings,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.viewport_shadow_sync_a2 = PointerProperty(
        type=VIEWPORTSHADOWSYNCA2_settings
    )


def unregister():
    del bpy.types.Scene.viewport_shadow_sync_a2
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
