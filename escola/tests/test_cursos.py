from typing import cast

from django.urls import reverse
from rest_framework import status
from rest_framework.response import Response
from rest_framework.test import APIClient, APITestCase
from django.contrib.auth.models import User

from escola.models import Curso


class CursosTestCase(APITestCase):
    client: APIClient

    def setUp(self) -> None:
        self.usuario = User.objects.create_superuser(
            username="admin", password="admin", email="admin@admin.com"
        )
        self.url = reverse("Cursos-list")
        self.client.force_authenticate(user=self.usuario)
        self.curso_01 = Curso.objects.create(
            codigo="T01",
            descricao="descrição do teste 01",
        )
        self.curso_02 = Curso.objects.create(
            codigo="T02",
            descricao="descrição do teste 02",
            nivel="I",
        )

    def test_requisicao_get_para_listar_cursos(self):
        """Teste de requisição GET"""
        response = cast(Response, self.client.get(self.url))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
