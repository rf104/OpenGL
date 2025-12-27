import glfw
from OpenGL.GL import *

if not glfw.init():
    raise Exception ("GLFW is not initializzed")

window = glfw.create_window(800,600,"HardCOde window created!!",None, None)

if not window:
    glfw.terminate()
    raise Exception ("Window is not created!!")

glfw.make_context_current(window)

while not glfw.window_should_close(window):
    glClear(GL_COLOR_BUFFER_BIT)

    glBegin(GL_TRIANGLES)
    glVertex2f(0.5,0.5)
    glVertex2f(-0.5,-0.5)
    glVertex2f(0.0,0.5)
    glEnd()

    glfw.poll_events()
    glfw.swap_buffers(window)

glfw.terminate()

