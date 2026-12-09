from typing import cast

from django.urls import reverse
from rest_framework import status
from rest_framework.response import Response
from rest_framework.test import APIClient, APITestCase
from django.contrib.auth.models import User
from django.contrib.auth import authenticate

class AuthenticationUserTestCase(APITestCase):
    client: APIClient

    def setUp(self) -> None:
        self.usuario = User.objects.create_superuser(username='admin', password='admin', email='admin@admin.com')
        self.url = reverse('Estudantes-list')

    def test_autenticacao_user_com_credenciais_corretas(self):
        """Teste que verifica a autenticação de um user com as credenciais corretas"""
        usuario = authenticate(username='admin', password='admin')

        self.assertTrue((usuario is not None) and usuario.is_authenticated)

    def test_autenticacao_user_com_username_incorreto(self):
        """Teste que verifica a autenticação com username incorreto"""
        usuario = authenticate(username='admn', password='admin')

        self.assertFalse((usuario is not None) and usuario.is_authenticated)

    def test_autenticacao_user_com_password_incorreto(self):
        """Teste que verifica a autenticação com password incorreto"""
        usuario = authenticate(username='admin', password='adm')

        self.assertFalse((usuario is not None) and usuario.is_authenticated)

    def test_requisicao_get_autorizada(self):
        """Teste que verifica uma requisição GET autorizada"""
        self.client.force_authenticate(self.usuario)
        response = cast(Response, self.client.get(self.url))

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_requisicao_get_nao_autorizada(self):
        """Teste que verifica uma requisição GET não autorizada"""
        response = cast(Response, self.client.get(self.url))

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)