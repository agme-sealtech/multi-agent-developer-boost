"""
Trello API Client
Maneja la integración con Trello para obtener y actualizar tareas
"""

import os
import requests
from typing import List, Dict, Optional
from dataclasses import dataclass


@dataclass
class TrelloCard:
    """Representa una tarjeta de Trello"""
    id: str
    name: str
    description: str
    url: str
    list_id: str
    list_name: str
    labels: List[str]
    members: List[str]


class TrelloClient:
    """Cliente para interactuar con la API de Trello"""

    def __init__(self, api_key: str = None, api_token: str = None, board_id: str = None):
        """
        Inicializa el cliente de Trello

        Args:
            api_key: API key de Trello
            api_token: Token de API de Trello
            board_id: ID del tablero de Trello
        """
        self.api_key = api_key or os.getenv('TRELLO_API_KEY')
        self.api_token = api_token or os.getenv('TRELLO_API_TOKEN')
        self.board_id = board_id or os.getenv('TRELLO_BOARD_ID')

        if not all([self.api_key, self.api_token, self.board_id]):
            raise ValueError("Trello API credentials are required")

        self.base_url = "https://api.trello.com/1"
        self.auth_params = {
            'key': self.api_key,
            'token': self.api_token
        }

    def get_card_by_id(self, card_id: str) -> Optional[TrelloCard]:
        """
        Obtiene una tarjeta por su ID

        Args:
            card_id: ID de la tarjeta

        Returns:
            TrelloCard o None si no se encuentra
        """
        url = f"{self.base_url}/cards/{card_id}"
        params = {**self.auth_params, 'fields': 'all', 'list': 'true'}

        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()

            return TrelloCard(
                id=data['id'],
                name=data['name'],
                description=data['desc'],
                url=data['url'],
                list_id=data['idList'],
                list_name=data.get('list', {}).get('name', ''),
                labels=[label['name'] for label in data.get('labels', [])],
                members=[member['id'] for member in data.get('members', [])]
            )
        except requests.RequestException as e:
            print(f"Error al obtener tarjeta {card_id}: {e}")
            return None

    def get_cards_in_list(self, list_name: str) -> List[TrelloCard]:
        """
        Obtiene todas las tarjetas en una lista específica

        Args:
            list_name: Nombre de la lista

        Returns:
            Lista de TrelloCard
        """
        # Primero obtenemos todas las listas del tablero
        lists_url = f"{self.base_url}/boards/{self.board_id}/lists"

        try:
            response = requests.get(lists_url, params=self.auth_params)
            response.raise_for_status()
            lists = response.json()

            # Buscamos la lista por nombre
            target_list = next((l for l in lists if l['name'] == list_name), None)

            if not target_list:
                print(f"Lista '{list_name}' no encontrada")
                return []

            # Obtenemos las tarjetas de esa lista
            cards_url = f"{self.base_url}/lists/{target_list['id']}/cards"
            response = requests.get(cards_url, params=self.auth_params)
            response.raise_for_status()
            cards_data = response.json()

            return [
                TrelloCard(
                    id=card['id'],
                    name=card['name'],
                    description=card['desc'],
                    url=card['url'],
                    list_id=card['idList'],
                    list_name=list_name,
                    labels=[label['name'] for label in card.get('labels', [])],
                    members=[member['id'] for member in card.get('members', [])]
                )
                for card in cards_data
            ]
        except requests.RequestException as e:
            print(f"Error al obtener tarjetas de la lista '{list_name}': {e}")
            return []

    def move_card_to_list(self, card_id: str, list_name: str) -> bool:
        """
        Mueve una tarjeta a otra lista

        Args:
            card_id: ID de la tarjeta
            list_name: Nombre de la lista destino

        Returns:
            True si se movió exitosamente, False en caso contrario
        """
        # Obtenemos el ID de la lista destino
        lists_url = f"{self.base_url}/boards/{self.board_id}/lists"

        try:
            response = requests.get(lists_url, params=self.auth_params)
            response.raise_for_status()
            lists = response.json()

            target_list = next((l for l in lists if l['name'] == list_name), None)

            if not target_list:
                print(f"Lista '{list_name}' no encontrada")
                return False

            # Movemos la tarjeta
            url = f"{self.base_url}/cards/{card_id}"
            params = {**self.auth_params, 'idList': target_list['id']}

            response = requests.put(url, params=params)
            response.raise_for_status()

            print(f"✅ Tarjeta movida a '{list_name}'")
            return True

        except requests.RequestException as e:
            print(f"Error al mover tarjeta: {e}")
            return False

    def add_comment_to_card(self, card_id: str, comment: str) -> bool:
        """
        Agrega un comentario a una tarjeta

        Args:
            card_id: ID de la tarjeta
            comment: Texto del comentario

        Returns:
            True si se agregó exitosamente, False en caso contrario
        """
        url = f"{self.base_url}/cards/{card_id}/actions/comments"
        params = {**self.auth_params, 'text': comment}

        try:
            response = requests.post(url, params=params)
            response.raise_for_status()
            print(f"✅ Comentario agregado a la tarjeta")
            return True
        except requests.RequestException as e:
            print(f"Error al agregar comentario: {e}")
            return False

    def update_card_description(self, card_id: str, description: str) -> bool:
        """
        Actualiza la descripción de una tarjeta

        Args:
            card_id: ID de la tarjeta
            description: Nueva descripción

        Returns:
            True si se actualizó exitosamente, False en caso contrario
        """
        url = f"{self.base_url}/cards/{card_id}"
        params = {**self.auth_params, 'desc': description}

        try:
            response = requests.put(url, params=params)
            response.raise_for_status()
            print(f"✅ Descripción actualizada")
            return True
        except requests.RequestException as e:
            print(f"Error al actualizar descripción: {e}")
            return False

    def update_phase(self, card_id: str, phase_name: str, comment: str, list_name: str = None) -> bool:
        """
        Actualiza la fase de una tarjeta: agrega comentario y opcionalmente mueve a lista

        Args:
            card_id: ID de la tarjeta
            phase_name: Nombre de la fase (ej: "Planning", "Development")
            comment: Comentario a agregar
            list_name: Lista destino (opcional, si None no mueve)

        Returns:
            True si se actualizó exitosamente
        """
        success = True

        # Agregar comentario
        phase_comment = f"### {phase_name}\n\n{comment}\n\n---\n*Actualizado automáticamente por Claude Multi-Agent*"

        if not self.add_comment_to_card(card_id, phase_comment):
            success = False

        # Mover a lista si se especifica
        if list_name:
            if not self.move_card_to_list(card_id, list_name):
                success = False

        return success
