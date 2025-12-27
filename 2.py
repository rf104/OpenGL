##adding color to the window 

import glfw
from OpenGL.GL import *

def main():

    state = glfw.init()
    assert(state!=None)

    window = glfw.create_window(800,600,"OpenGLWINDOW",None,None)
    assert(window!=None)

    glfw.make_context_current(window)

    while not glfw.window_should_close(window):
        
        # glClear(GL_COLOR_BUFFER_BIT)
        # glClearColor(1.0,0.0,1.0,1.0)
        
        # # glClearColor(1.0, 0.0, 1.0, 1.0)   # Pink background
        # # glClear(GL_COLOR_BUFFER_BIT)
        
        # glfw.swap_buffers(window)
        # glfw.poll_events()

        glfw.poll_events()

        glClear(GL_COLOR_BUFFER_BIT)

        if (glfw.get_key(window,glfw.KEY_W) == glfw.PRESS):
            glClearColor(0,1,0,1)
        if (glfw.get_key(window,glfw.KEY_S)== glfw.PRESS):
            glClearColor(1,0,1,1)

        # mouse click 
        if(glfw.get_mouse_button(window,glfw.MOUSE_BUTTON_LEFT)==glfw.PRESS):
            glClearColor(0,1,1,1)
        if(glfw.get_mouse_button(window,glfw.MOUSE_BUTTON_RIGHT)==glfw.PRESS):
            glClearColor(0,1,0,0)

        glfw.swap_buffers(window)


    glfw.terminate()

if __name__ == "__main__":
    main()