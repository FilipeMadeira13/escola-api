from typing import cast

from django.urls import reverse
from rest_framework import status
from rest_framework.response import Response
from rest_framework.test import APIClient, APITestCase
from django.contrib.auth.models import User

from escola.models import Estudante
from escola.serializers import EstudanteSerializer


class EstudantesTestCase(APITestCase):
    client: APIClient

    def setUp(self) -> None:
        self.usuario = User.objects.create_superuser(
            username="admin", password="admin", email="admin@admin.com"
        )
        self.url = reverse("Estudantes-list")
        self.client.force_authenticate(user=self.usuario)
        self.estudante_01 = Estudante.objects.create(
            nome="Estudante Teste UM",
            email="estudanteteste01@gmail.com",
            cpf="86178844018",
            data_nascimento="2021-02-01",
            numero_celular="85 99999-9999",
        )
        self.estudante_02 = Estudante.objects.create(
            nome="Estudante Teste DOIS",
            email="estudanteteste02@gmail.com",
            cpf="74474075005",
            data_nascimento="2021-02-01",
            numero_celular="85 99999-9999",
        )

    def test_requisicao_get_para_listar_estudantes(self):
        """Teste de requisição GET"""
        response = cast(Response, self.client.get(self.url))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_requisicao_get_para_listar_um_estudante(self):
        """Teste de requisição GET para um estudante"""
        response = cast(Response, self.client.get(self.url + '1/'))
        dados_estudante = Estudante.objects.get(pk=1)
        dados_estudante_serializados = EstudanteSerializer(instance=dados_estudante).data

        self.assertEqual(response.data, dados_estudante_serializados)

    def test_requisicao_post_para_criar_um_estudante(self):
        """Teste de requisição POST para um estudante"""
        dados = {
            'nome': 'teste',
            'email': 'teste@gmail.com',
            'cpf': '26685233036',
            'data_nascimento': '2007-08-04',
            'numero_celular': '85 99999-9999'
        }
        response = cast(Response, self.client.post(self.url, dados))

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)