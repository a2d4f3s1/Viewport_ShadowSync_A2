"""Add-on preferences for ViewportShadowSyncA2."""
import bpy
from bpy.props import StringProperty
from bpy.types import AddonPreferences

from . import panels

DEFAULT_CATEGORY = "ShadowSync"


def _update_category(self, context):
    panels.apply_category(self.panel_category)


class VIEWPORTSHADOWSYNCA2_AddonPreferences(AddonPreferences):
    bl_idname = __package__

    panel_category: StringProperty(
        name="Category (N-Panel)",
        description="Tab category in the N-panel sidebar (bl_category)",
        default=DEFAULT_CATEGORY,
        update=_update_category,
    )

    def draw(self, context):
        layout = self.layout
        box = layout.box()
        box.label(text="General")
        box.prop(self, "panel_category")


def register():
    bpy.utils.register_class(VIEWPORTSHADOWSYNCA2_AddonPreferences)


def unregister():
    bpy.utils.unregister_class(VIEWPORTSHADOWSYNCA2_AddonPreferences)
