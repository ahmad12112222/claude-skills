import moderngl;c=moderngl.create_standalone_context(backend='egl');print(c.info['GL_RENDERER'],'| OpenGL',c.info['GL_VERSION'])
