"""
ASGI config for core project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

application = get_asgi_application()

"""
Asynchronous Server Gateway Interface (ASGI)
is a specification that allows for asynchronous communication between web servers and applications. 
ASGI is designed to handle long-lived connections, such as WebSockets, and can support both synchronous and asynchronous applications.
"""


# synchronous / asynchronous