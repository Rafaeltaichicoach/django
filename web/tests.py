from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Producto


class ProductoCrudTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='tester',
            password='12345',
        )
        self.producto = Producto.objects.create(
            titulo='Producto inicial',
            contenido='Contenido inicial',
            autor=self.user,
            publicado=True,
        )

    def test_editar_producto_muestra_mensaje_de_exito(self):
        self.client.login(username='tester', password='12345')

        response = self.client.post(
            reverse('editar_producto', args=[self.producto.pk]),
            {
                'titulo': 'Producto actualizado',
                'contenido': 'Contenido actualizado',
                'publicado': True,
            },
            follow=True,
        )

        self.assertContains(response, '¡Producto actualizado!')
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.titulo, 'Producto actualizado')

    def test_contenido_se_guarda_en_texto_plano_y_se_muestra_correctamente(self):
        producto = Producto.objects.create(
            titulo='Producto claro',
            contenido='Texto claro',
            autor=self.user,
            publicado=True,
        )

        producto.refresh_from_db()

        self.assertEqual(producto.contenido, 'Texto claro')
        self.assertEqual(producto.contenido_descifrado, 'Texto claro')

        self.client.login(username='tester', password='12345')
        response = self.client.get(reverse('detalle_producto', args=[producto.pk]))
        self.assertContains(response, 'Texto claro')

    def test_usuario_puede_crear_editar_y_eliminar_un_producto(self):
        self.client.login(username='tester', password='12345')

        crear_response = self.client.post(
            reverse('crear_producto'),
            {
                'titulo': 'Producto nuevo',
                'contenido': 'Contenido nuevo',
                'publicado': True,
            },
        )
        self.assertEqual(crear_response.status_code, 302)

        producto = Producto.objects.get(titulo='Producto nuevo')

        editar_response = self.client.post(
            reverse('editar_producto', args=[producto.pk]),
            {
                'titulo': 'Producto modificado',
                'contenido': 'Contenido modificado',
                'publicado': False,
            },
        )
        self.assertEqual(editar_response.status_code, 302)

        producto.refresh_from_db()
        self.assertEqual(producto.titulo, 'Producto modificado')
        self.assertFalse(producto.publicado)

        eliminar_response = self.client.post(reverse('eliminar_producto', args=[producto.pk]))
        self.assertEqual(eliminar_response.status_code, 302)
        self.assertFalse(Producto.objects.filter(pk=producto.pk).exists())
