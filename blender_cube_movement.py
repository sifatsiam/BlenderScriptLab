import bpy
from mathutils import Vector


class ModalWASDOperator(bpy.types.Operator):
  """Move the active object using WASD keys like a video game character"""

  bl_idname = "object.modal_wasd_operator"
  bl_label = "WASD Object Movement"

  def execute(self, context):
    self.object = context.active_object
    if not self.object:
      self.report({'ERROR'}, 'No active object selected!')
      return {'CANCELLED'}

    # Movement speed units per frame
    self.speed = 0.1

    # Track pressed keys
    self.keys = {'W': False, 'A': False, 'S': False, 'D': False}

    # Add a modal handler to the window manager
    context.window_manager.modal_handler_add(self)
    self.report(
        {'INFO'},
        'WASD Movement Active: Use W/A/S/D to move, ESC to exit.',
    )
    return {'RUNNING_MODAL'}

  def modal(self, context, event):
    # Exit modal on ESC or right-click
    if event.type in {'ESC', 'RIGHTMOUSE'}:
      self.report({'INFO'}, 'WASD Movement Stops.')
      return {'FINISHED'}

    # Track key presses and releases
    if event.type == 'W':
      if event.value == 'PRESS':
        self.keys['W'] = True
      elif event.value == 'RELEASE':
        self.keys['W'] = False
    elif event.type == 'S':
      if event.value == 'PRESS':
        self.keys['S'] = True
      elif event.value == 'RELEASE':
        self.keys['S'] = False
    elif event.type == 'A':
      if event.value == 'PRESS':
        self.keys['A'] = True
      elif event.value == 'RELEASE':
        self.keys['A'] = False
    elif event.type == 'D':
      if event.value == 'PRESS':
        self.keys['D'] = True
      elif event.value == 'RELEASE':
        self.keys['D'] = False

    # Calculate movement vector based on active keys
    move_vector = Vector((0.0, 0.0, 0.0))
    if self.keys['W']:
      move_vector.y += 1.0  # Forward (Y+)
    if self.keys['S']:
      move_vector.y -= 1.0  # Backward (Y-)
    if self.keys['A']:
      move_vector.x -= 1.0  # Left (X-)
    if self.keys['D']:
      move_vector.x += 1.0  # Right (X+)

    # Apply movement if any key is held down
    if move_vector.length > 0:
      move_vector.normalize()
      self.object.location += move_vector * self.speed
      # Force viewport update
      context.area.tag_redraw()

    # Keep passing events through while running modal loop
    return {'RUNNING_MODAL'}


def register():
  bpy.utils.register_class(ModalWASDOperator)


def unregister():
  bpy.utils.unregister_class(ModalWASDOperator)


if __name__ == '__main__':
  register()

  # Automatically run the operator upon script execution
  bpy.ops.object.modal_wasd_operator()