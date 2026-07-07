import base64
import binascii
import hashlib

from django.conf import settings
from django.db import models
from django.contrib.auth.models import User  # ← tabla users que trae Django


def cifrar_datos(texto):
    if not texto:
        return ''

    key = hashlib.sha256(settings.SECRET_KEY.encode('utf-8')).digest()
    datos = texto.encode('utf-8')
    datos_cifrados = bytes(b ^ key[i % len(key)] for i, b in enumerate(datos))
    return base64.b64encode(datos_cifrados).decode('ascii')


def descifrar_datos(texto_cifrado):
    if not texto_cifrado:
        return ''

    key = hashlib.sha256(settings.SECRET_KEY.encode('utf-8')).digest()
    datos = base64.b64decode(texto_cifrado.encode('ascii'))
    datos_descifrados = bytes(b ^ key[i % len(key)] for i, b in enumerate(datos))
    return datos_descifrados.decode('utf-8')


class Producto(models.Model):
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    autor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,   # si se borra el usuario, se borran sus artículos
        related_name='productos'
    )
    publicado = models.BooleanField(default=False)
    fecha_creacion = models.DateTimeField(auto_now_add=True)  # se llena automáticamente
    fecha_actualizacion = models.DateTimeField(auto_now=True) # se actualiza automáticamente

    @property
    def contenido_descifrado(self):
        try:
            return descifrar_datos(self.contenido)
        except (binascii.Error, UnicodeDecodeError, ValueError):
            return self.contenido

    def save(self, *args, **kwargs):
        if self.contenido is None:
            self.contenido = ''
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titulo

    class Meta:
        ordering = ['-fecha_creacion']  # más recientes primero
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'
