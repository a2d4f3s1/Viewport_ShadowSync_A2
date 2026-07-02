"""N-panel UI for ViewportShadowSyncA2."""
import bpy
from bpy.types import Panel

DEFAULT_CATEGORY = "ShadowSync"


class VIEWPORTSHADOWSYNCA2_PT_main(Panel):
    bl_label = "Shadow Sync"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = DEFAULT_CATEGORY

    def draw(self, context):
        layout = self.layout
        settings = context.scene.viewport_shadow_sync_a2

        layout.prop(settings, "target_light")
        layout.prop(settings, "live_sync", toggle=True, icon="LINKED")

        # Mirror of the gear popover next to the Shadow checkbox in the
        # Viewport Shading popover, plus the per-viewport shadow toggles.
        box = layout.box()
        box.label(text="Viewport Shadow Settings")
        display = context.scene.display
        box.prop(display, "light_direction")
        box.prop(display, "shadow_shift")
        box.prop(display, "shadow_focus")
        space = context.space_data
        if space is not None and space.type == 'VIEW_3D':
            shading = space.shading
            box.prop(shading, "show_shadows")
            row = box.row()
            row.active = shading.show_shadows
            row.prop(shading, "shadow_intensity")


# Panels whose bl_category follows the user-configurable preference.
CATEGORY_PANELS = (
    VIEWPORTSHADOWSYNCA2_PT_main,
)


def apply_category(category):
    """Re-register category panels so a changed bl_category takes effect."""
    category = (category or "").strip() or DEFAULT_CATEGORY
    for cls in CATEGORY_PANELS:
        try:
            bpy.utils.unregister_class(cls)
        except RuntimeError:
            pass
        cls.bl_category = category
        bpy.utils.register_class(cls)


def register():
    category = DEFAULT_CATEGORY
    try:
        prefs = bpy.context.preferences.addons[__package__].preferences
        category = (prefs.panel_category or "").strip() or DEFAULT_CATEGORY
    except (KeyError, AttributeError):
        pass
    apply_category(category)


def unregister():
    for cls in CATEGORY_PANELS:
        try:
            bpy.utils.unregister_class(cls)
        except RuntimeError:
            pass
