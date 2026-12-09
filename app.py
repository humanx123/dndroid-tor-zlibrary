#!/usr/bin/env python3
"""
Droid Tor ZLibrary - Aplicación Kivy para Android
Interfaz gráfica principal que integra Tor, ZLibrary y servicios de IA.
"""

import os
import sys
import json
import threading
from pathlib import Path

# Kivy configuration - must be before kivy imports
os.environ['KIVY_LOG_LEVEL'] = 'info'

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.uix.progressbar import ProgressBar
from kivy.uix.spinner import Spinner
from kivy.clock import Clock
from kivy.properties import StringProperty, BooleanProperty, NumericProperty
from kivy.core.window import Window

# Import our modules
from main import TorManager, ZLibraryAPI, AIService, load_config, save_config, logger

# App constants
APP_NAME = "Droid Tor ZLibrary"
VERSION = "1.0.0"


class SearchResultItem(BoxLayout):
    """Widget para mostrar un resultado de búsqueda."""

    title = StringProperty("")
    author = StringProperty("")
    year = StringProperty("")
    format_type = StringProperty("")

    def __init__(self, result_data=None, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.size_hint_y = None
        self.height = 100
        self.padding = 10
        self.spacing = 5

        if result_data:
            self.title = result_data.get('title', 'Sin título')
            self.author = result_data.get('author', 'Autor desconocido')
            self.year = str(result_data.get('year', ''))
            self.format_type = result_data.get('format', 'PDF')

        # Build UI
        self._build_ui()

    def _build_ui(self):
        # Title
        title_label = Label(
            text=self.title,
            font_size='16sp',
            bold=True,
            halign='left',
            valign='middle',
            size_hint_y=0.5
        )
        title_label.bind(size=title_label.setter('text_size'))
        self.add_widget(title_label)

        # Info row
        info_layout = BoxLayout(orientation='horizontal', size_hint_y=0.3)
        info_layout.add_widget(Label(
            text=f"Autor: {self.author}",
            font_size='12sp',
            halign='left'
        ))
        info_layout.add_widget(Label(
            text=f"Año: {self.year}",
            font_size='12sp'
        ))
        info_layout.add_widget(Label(
            text=f"Formato: {self.format_type}",
            font_size='12sp'
        ))
        self.add_widget(info_layout)

        # Download button
        download_btn = Button(
            text="Descargar",
            size_hint=(0.3, 0.2),
            pos_hint={'right': 1}
        )
        download_btn.bind(on_press=self.on_download)
        self.add_widget(download_btn)

    def on_download(self, instance):
        """Manejar descarga del item."""
        logger.info(f"Iniciando descarga de: {self.title}")
        # TODO: Implementar descarga real


class MainScreen(BoxLayout):
    """Pantalla principal de la aplicación."""

    tor_status = StringProperty("Desconectado")
    ai_status = StringProperty("No configurado")
    search_status = StringProperty("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 10
        self.spacing = 10

        # Initialize managers
        self.config = load_config()
        self.tor_manager = TorManager()
        self.zlibrary = ZLibraryAPI()
        self.ai_service = AIService()

        # Build UI
        self._build_header()
        self._build_search_section()
        self._build_results_section()
        self._build_status_bar()

    def _build_header(self):
        """Construir encabezado con título y controles."""
        header = BoxLayout(orientation='horizontal', size_hint_y=0.1)

        # Logo/Title
        title = Label(
            text=f"[b]{APP_NAME}[/b]",
            markup=True,
            font_size='24sp',
            size_hint_x=0.6
        )
        header.add_widget(title)

        # Tor button
        self.tor_btn = Button(
            text="🧅 Conectar Tor",
            size_hint_x=0.2
        )
        self.tor_btn.bind(on_press=self.toggle_tor)
        header.add_widget(self.tor_btn)

        # Settings button
        settings_btn = Button(
            text="⚙️",
            size_hint_x=0.1
        )
        settings_btn.bind(on_press=self.open_settings)
        header.add_widget(settings_btn)

        self.add_widget(header)

    def _build_search_section(self):
        """Construir sección de búsqueda."""
        search_box = BoxLayout(orientation='horizontal', size_hint_y=0.1)

        # Search input
        self.search_input = TextInput(
            hint_text="Buscar libros, autores, temas...",
            multiline=False,
            size_hint_x=0.7
        )
        self.search_input.bind(on_text_validate=self.do_search)
        search_box.add_widget(self.search_input)

        # Category spinner
        self.category_spinner = Spinner(
            text='Todos',
            values=('Todos', 'Libros', 'Artículos', 'Papers'),
            size_hint_x=0.15
        )
        search_box.add_widget(self.category_spinner)

        # Search button
        search_btn = Button(
            text="🔍 Buscar",
            size_hint_x=0.15
        )
        search_btn.bind(on_press=self.do_search)
        search_box.add_widget(search_btn)

        self.add_widget(search_box)

    def _build_results_section(self):
        """Construir sección de resultados."""
        # Results container with scroll
        self.results_scroll = ScrollView(size_hint_y=0.7)
        self.results_layout = GridLayout(
            cols=1,
            spacing=10,
            size_hint_y=None
        )
        self.results_layout.bind(minimum_height=self.results_layout.setter('height'))

        # Placeholder message
        self.placeholder = Label(
            text="Ingrese un término de búsqueda\npara encontrar contenido",
            font_size='18sp',
            halign='center'
        )
        self.results_layout.add_widget(self.placeholder)

        self.results_scroll.add_widget(self.results_layout)
        self.add_widget(self.results_scroll)

    def _build_status_bar(self):
        """Construir barra de estado inferior."""
        status_bar = BoxLayout(orientation='horizontal', size_hint_y=0.05)

        # Tor status
        self.tor_status_label = Label(
            text=f"Tor: {self.tor_status}",
            size_hint_x=0.3
        )
        status_bar.add_widget(self.tor_status_label)

        # AI status
        self.ai_status_label = Label(
            text=f"IA: {self.ai_status}",
            size_hint_x=0.3
        )
        status_bar.add_widget(self.ai_status_label)

        # Search status
        self.search_status_label = Label(
            text=self.search_status,
            size_hint_x=0.4
        )
        status_bar.add_widget(self.search_status_label)

        self.add_widget(status_bar)

    def toggle_tor(self, instance):
        """Alternar conexión Tor."""
        if self.tor_manager.is_connected:
            self.tor_manager.stop_tor()
            self.tor_status = "Desconectado"
            self.tor_btn.text = "🧅 Conectar Tor"
        else:
            # Start Tor in background thread
            def start_tor_thread():
                success = self.tor_manager.start_tor()
                Clock.schedule_once(lambda dt: self._update_tor_status(success))

            self.tor_btn.text = "Conectando..."
            threading.Thread(target=start_tor_thread, daemon=True).start()

        self._update_status_labels()

    def _update_tor_status(self, success):
        """Actualizar estado de Tor después de conexión."""
        if success:
            self.tor_status = "Conectado"
            self.tor_btn.text = "🧅 Desconectar"
        else:
            self.tor_status = "Error"
            self.tor_btn.text = "🧅 Reintentar"
        self._update_status_labels()

    def _update_status_labels(self):
        """Actualizar etiquetas de estado."""
        self.tor_status_label.text = f"Tor: {self.tor_status}"
        self.ai_status_label.text = f"IA: {self.ai_status}"
        self.search_status_label.text = self.search_status

    def do_search(self, instance=None):
        """Realizar búsqueda."""
        query = self.search_input.text.strip()
        if not query:
            return

        self.search_status = f"Buscando: {query}..."
        self._update_status_labels()

        # Clear previous results
        self.results_layout.clear_widgets()

        # Add loading indicator
        loading = Label(text="Buscando...", font_size='16sp')
        self.results_layout.add_widget(loading)

        # Search in background
        def search_thread():
            results = self.zlibrary.search(query)
            Clock.schedule_once(lambda dt: self._display_results(results))

        threading.Thread(target=search_thread, daemon=True).start()

    def _display_results(self, results):
        """Mostrar resultados de búsqueda."""
        self.results_layout.clear_widgets()

        if not results.get('results'):
            # Show demo results for now
            demo_results = [
                {'title': 'Python para Principiantes', 'author': 'John Doe', 'year': 2023, 'format': 'PDF'},
                {'title': 'Machine Learning Avanzado', 'author': 'Jane Smith', 'year': 2024, 'format': 'EPUB'},
                {'title': 'Redes Neuronales', 'author': 'AI Expert', 'year': 2022, 'format': 'PDF'},
            ]

            for result in demo_results:
                item = SearchResultItem(result_data=result)
                self.results_layout.add_widget(item)

            self.search_status = f"3 resultados (demo)"
        else:
            for result in results['results']:
                item = SearchResultItem(result_data=result)
                self.results_layout.add_widget(item)

            self.search_status = f"{results['total']} resultados"

        self._update_status_labels()

    def open_settings(self, instance):
        """Abrir ventana de configuración."""
        content = BoxLayout(orientation='vertical', padding=20, spacing=10)

        # API Key input
        api_layout = BoxLayout(orientation='horizontal', size_hint_y=0.2)
        api_layout.add_widget(Label(text="API Key IA:", size_hint_x=0.3))
        self.api_key_input = TextInput(
            text=self.config.get('ai_api_key', ''),
            password=True,
            multiline=False,
            size_hint_x=0.7
        )
        api_layout.add_widget(self.api_key_input)
        content.add_widget(api_layout)

        # Tor password input
        tor_layout = BoxLayout(orientation='horizontal', size_hint_y=0.2)
        tor_layout.add_widget(Label(text="Contraseña Tor:", size_hint_x=0.3))
        self.tor_pass_input = TextInput(
            text=self.config.get('tor_control_password', ''),
            password=True,
            multiline=False,
            size_hint_x=0.7
        )
        tor_layout.add_widget(self.tor_pass_input)
        content.add_widget(tor_layout)

        # Save button
        save_btn = Button(text="Guardar", size_hint_y=0.2)
        save_btn.bind(on_press=self._save_settings)
        content.add_widget(save_btn)

        # Create popup
        self.settings_popup = Popup(
            title="Configuración",
            content=content,
            size_hint=(0.8, 0.5)
        )
        self.settings_popup.open()

    def _save_settings(self, instance):
        """Guardar configuración."""
        self.config['ai_api_key'] = self.api_key_input.text
        self.config['tor_control_password'] = self.tor_pass_input.text
        save_config(self.config)

        # Update AI service
        if self.config.get('ai_api_key'):
            self.ai_service.set_api_key(self.config['ai_api_key'])
            self.ai_status = "Configurado"

        self._update_status_labels()
        self.settings_popup.dismiss()


class DroidTorZLibraryApp(App):
    """Aplicación principal Kivy."""

    def build(self):
        """Construir la aplicación."""
        self.title = APP_NAME
        Window.clearcolor = (0.95, 0.95, 0.95, 1)
        return MainScreen()

    def on_start(self):
        """Callback al iniciar la aplicación."""
        logger.info(f"{APP_NAME} v{VERSION} iniciado")

    def on_stop(self):
        """Callback al detener la aplicación."""
        logger.info(f"{APP_NAME} detenido")


def main():
    """Punto de entrada principal."""
    app = DroidTorZLibraryApp()
    app.run()


if __name__ == "__main__":
    main()
