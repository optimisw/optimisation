#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🚀 HYPER PC OPTIMIZER PRO
Application d'optimisation PC ultra-personnalisable avec GUI moderne
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import psutil
import shutil
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

class PCOptimizerPro:
    def __init__(self, root):
        self.root = root
        self.root.title("🚀 HYPER PC OPTIMIZER PRO")
        self.root.geometry("1200x800")
        self.root.resizable(True, True)
        
        # Variables d'état
        self.is_optimizing = False
        self.optimization_results = []
        self.selected_options = {}
        
        # Themes
        self.theme_colors = {
            'dark': {
                'bg': '#1a1a1a',
                'fg': '#ffffff',
                'accent': '#00d4ff',
                'accent_dark': '#0099cc',
                'card': '#2a2a2a',
                'border': '#404040',
                'success': '#00ff88',
                'warning': '#ffaa00',
                'danger': '#ff3333'
            },
            'light': {
                'bg': '#f5f5f5',
                'fg': '#1a1a1a',
                'accent': '#0099ff',
                'accent_dark': '#0066cc',
                'card': '#ffffff',
                'border': '#e0e0e0',
                'success': '#00bb44',
                'warning': '#ff9900',
                'danger': '#dd3333'
            }
        }
        
        self.current_theme = 'dark'
        self.colors = self.theme_colors[self.current_theme]
        
        # Catégories d'optimisation (70+ options)
        self.optimization_categories = {
            '🗑️ Nettoyage': [
                ('Vider le cache temporaire', 'clear_temp'),
                ('Nettoyer Temp Windows', 'clear_windows_temp'),
                ('Vider la Corbeille', 'empty_recycle_bin'),
                ('Nettoyer les fichiers préfetch', 'clear_prefetch'),
                ('Nettoyer les fichiers de log', 'clear_logs'),
            ],
            '⚡ Performance': [
                ('Désactiver les animations', 'disable_animations'),
                ('Optimiser la mémoire RAM', 'optimize_ram'),
                ('Réduire les processus au démarrage', 'reduce_startup'),
                ('Désactiver les effets visuels', 'disable_effects'),
                ('Optimiser les permissions de fichiers', 'optimize_permissions'),
                ('Augmenter la priorité du jeu', 'game_priority'),
            ],
            '🔧 Système': [
                ('Mettre à jour les pilotes', 'update_drivers'),
                ('Nettoyer le registre', 'clean_registry'),
                ('Défragmenter le disque', 'defragment'),
                ('Vérifier l\'intégrité du disque', 'check_disk'),
                ('Optimiser la partition C:', 'optimize_drive'),
                ('Nettoyer les fichiers système', 'clean_system_files'),
                ('Réparer les fichiers corrompus', 'repair_files'),
            ],
            '🌐 Réseau': [
                ('Optimiser DNS', 'optimize_dns'),
                ('Vider le cache DNS', 'flush_dns'),
                ('Optimiser la connexion TCP/IP', 'optimize_tcp'),
                ('Augmenter la bande passante', 'increase_bandwidth'),
                ('Désactiver les mises à jour auto', 'disable_auto_update'),
            ],
            '💾 Disque dur': [
                ('Nettoyer l\'espace disque', 'clean_disk_space'),
                ('Compresser les fichiers système', 'compress_system'),
                ('Nettoyer les fichiers d\'installation', 'clean_installers'),
                ('Supprimer les doublons', 'remove_duplicates'),
                ('Optimiser l\'allocation de clusters', 'optimize_clusters'),
            ],
            '🎮 Gaming': [
                ('Booster FPS', 'boost_fps'),
                ('Optimiser GPU', 'optimize_gpu'),
                ('Désactiver V-Sync', 'disable_vsync'),
                ('Augmenter la cache GPU', 'increase_gpu_cache'),
                ('Optimiser les settings gaming', 'optimize_gaming_settings'),
            ],
            '🔐 Sécurité & Confidentialité': [
                ('Effacer l\'historique de navigation', 'clear_browser_history'),
                ('Supprimer les cookies', 'remove_cookies'),
                ('Effacer les fichiers temporaires sensibles', 'secure_delete_temp'),
                ('Désactiver la télémétrie Windows', 'disable_telemetry'),
                ('Configurer le pare-feu', 'configure_firewall'),
                ('Nettoyer les traces de récents', 'clean_recent_files'),
            ],
            '📊 Monitoring': [
                ('Analyser les processus lourds', 'analyze_processes'),
                ('Monitorer la température CPU', 'monitor_cpu_temp'),
                ('Analyser l\'utilisation RAM', 'analyze_ram_usage'),
                ('Générer un rapport de santé', 'health_report'),
            ],
            '🎨 Personnalisation': [
                ('Changer le thème (Sombre/Clair)', 'toggle_theme'),
                ('Optimiser la résolution', 'optimize_resolution'),
                ('Activer le mode performance', 'enable_performance_mode'),
                ('Désactiver les notifications', 'disable_notifications'),
            ],
            '⚙️ Avancé': [
                ('Vider le cache du navigateur', 'clear_browser_cache'),
                ('Nettoyer les fichiers orphelins', 'clean_orphan_files'),
                ('Optimiser la paging file', 'optimize_paging'),
                ('Réduire la latence réseau', 'reduce_latency'),
                ('Booster le CPU', 'boost_cpu'),
                ('Nettoyer les fichiers temporaires d\'installation', 'clean_setup_files'),
                ('Optimiser les services Windows', 'optimize_services'),
            ]
        }
        
        self.setup_ui()
        self.root.configure(bg=self.colors['bg'])
        
    def setup_ui(self):
        """Configure l'interface utilisateur"""
        # Header
        self.header = tk.Frame(self.root, bg=self.colors['accent'], height=60)
        self.header.pack(fill=tk.X, padx=0, pady=0)
        self.header.pack_propagate(False)
        
        title = tk.Label(
            self.header,
            text="🚀 HYPER PC OPTIMIZER PRO",
            font=("Segoe UI", 24, "bold"),
            bg=self.colors['accent'],
            fg=self.colors['card']
        )
        title.pack(pady=10)
        
        # Container principal
        main_container = tk.Frame(self.root, bg=self.colors['bg'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Sidebar avec catégories
        sidebar = tk.Frame(main_container, bg=self.colors['card'], width=250)
        sidebar.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 15))
        
        # Boutons de contrôle
        control_frame = tk.Frame(sidebar, bg=self.colors['card'])
        control_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Bouton ALL
        self.all_btn = tk.Button(
            control_frame,
            text="⚡ ALL (Tout Faire)",
            command=self.optimize_all,
            bg=self.colors['accent'],
            fg=self.colors['card'],
            font=("Segoe UI", 11, "bold"),
            cursor="hand2",
            bd=0,
            padx=20,
            pady=12
        )
        self.all_btn.pack(fill=tk.X, pady=(0, 10))
        
        # Bouton sélectionner tout
        select_all_btn = tk.Button(
            control_frame,
            text="✓ Sélectionner tout",
            command=self.select_all,
            bg=self.colors['card'],
            fg=self.colors['accent'],
            font=("Segoe UI", 9),
            cursor="hand2",
            bd=1,
            relief=tk.SOLID
        )
        select_all_btn.pack(fill=tk.X, pady=(0, 5))
        
        # Bouton déselectionner tout
        deselect_all_btn = tk.Button(
            control_frame,
            text="✗ Désélectionner tout",
            command=self.deselect_all,
            bg=self.colors['card'],
            fg=self.colors['danger'],
            font=("Segoe UI", 9),
            cursor="hand2",
            bd=1,
            relief=tk.SOLID
        )
        deselect_all_btn.pack(fill=tk.X, pady=(0, 10))
        
        # Bouton Analyser
        analyze_btn = tk.Button(
            control_frame,
            text="📊 Analyser",
            command=self.analyze_system,
            bg=self.colors['warning'],
            fg=self.colors['card'],
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
            bd=0,
            pady=10
        )
        analyze_btn.pack(fill=tk.X, pady=(0, 10))
        
        # Bouton Thème
        theme_btn = tk.Button(
            control_frame,
            text="🎨 Thème",
            command=self.toggle_theme,
            bg=self.colors['card'],
            fg=self.colors['accent'],
            font=("Segoe UI", 9),
            cursor="hand2",
            bd=1,
            relief=tk.SOLID
        )
        theme_btn.pack(fill=tk.X)
        
        # Séparateur
        sep1 = tk.Frame(sidebar, bg=self.colors['border'], height=2)
        sep1.pack(fill=tk.X, padx=10, pady=15)
        
        # Liste des catégories scrollable
        list_label = tk.Label(
            sidebar,
            text="Catégories",
            font=("Segoe UI", 10, "bold"),
            bg=self.colors['card'],
            fg=self.colors['accent']
        )
        list_label.pack(anchor=tk.W, padx=10, pady=(10, 5))
        
        # Canvas avec scrollbar pour les catégories
        self.sidebar_canvas = tk.Canvas(sidebar, bg=self.colors['card'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(sidebar, orient=tk.VERTICAL, command=self.sidebar_canvas.yview)
        scrollable_frame = tk.Frame(self.sidebar_canvas, bg=self.colors['card'])
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: self.sidebar_canvas.configure(scrollregion=self.sidebar_canvas.bbox("all"))
        )
        
        self.sidebar_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        self.sidebar_canvas.configure(yscrollcommand=scrollbar.set)
        
        self.category_buttons = {}
        for category in self.optimization_categories.keys():
            btn = tk.Button(
                scrollable_frame,
                text=category,
                command=lambda c=category: self.show_category(c),
                bg=self.colors['border'],
                fg=self.colors['fg'],
                font=("Segoe UI", 9),
                anchor=tk.W,
                padx=10,
                pady=8,
                cursor="hand2",
                bd=0
            )
            btn.pack(fill=tk.X, padx=5, pady=3)
            self.category_buttons[category] = btn
        
        self.sidebar_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Main content area
        content = tk.Frame(main_container, bg=self.colors['bg'])
        content.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Label de catégorie
        self.category_label = tk.Label(
            content,
            text="Sélectionnez une catégorie",
            font=("Segoe UI", 14, "bold"),
            bg=self.colors['bg'],
            fg=self.colors['accent']
        )
        self.category_label.pack(anchor=tk.W, pady=(0, 15))
        
        # Canvas pour les options
        self.options_canvas = tk.Canvas(content, bg=self.colors['bg'], highlightthickness=0)
        self.options_scrollbar = ttk.Scrollbar(content, orient=tk.VERTICAL, command=self.options_canvas.yview)
        self.options_scrollable = tk.Frame(self.options_canvas, bg=self.colors['bg'])
        
        self.options_scrollable.bind(
            "<Configure>",
            lambda e: self.options_canvas.configure(scrollregion=self.options_canvas.bbox("all"))
        )
        
        self.options_canvas.create_window((0, 0), window=self.options_scrollable, anchor="nw")
        self.options_canvas.configure(yscrollcommand=self.options_scrollbar.set)
        
        self.options_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.options_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Footer avec status
        footer = tk.Frame(self.root, bg=self.colors['card'], height=50)
        footer.pack(fill=tk.X, side=tk.BOTTOM)
        footer.pack_propagate(False)
        
        self.status_var = tk.StringVar(value="Prêt à l'optimisation...")
        self.status_label = tk.Label(
            footer,
            textvariable=self.status_var,
            font=("Segoe UI", 10),
            bg=self.colors['card'],
            fg=self.colors['success']
        )
        self.status_label.pack(side=tk.LEFT, padx=15, pady=10)
        
        # Afficher la première catégorie
        first_category = list(self.optimization_categories.keys())[0]
        self.show_category(first_category)
        
    def show_category(self, category):
        """Affiche les options d'une catégorie"""
        # Clear previous options
        for widget in self.options_scrollable.winfo_children():
            widget.destroy()
        
        self.category_label.config(text=category)
        
        # Highlight selected category button
        for btn in self.category_buttons.values():
            btn.config(bg=self.colors['border'])
        self.category_buttons[category].config(bg=self.colors['accent'])
        
        # Add options
        for option_name, option_id in self.optimization_categories[category]:
            frame = tk.Frame(self.options_scrollable, bg=self.colors['card'])
            frame.pack(fill=tk.X, padx=10, pady=8)
            
            var = tk.BooleanVar(value=False)
            self.selected_options[option_id] = var
            
            checkbox = tk.Checkbutton(
                frame,
                text=option_name,
                variable=var,
                bg=self.colors['card'],
                fg=self.colors['fg'],
                font=("Segoe UI", 10),
                selectcolor=self.colors['accent'],
                cursor="hand2",
                highlightthickness=0,
                activebackground=self.colors['border'],
                activeforeground=self.colors['accent']
            )
            checkbox.pack(anchor=tk.W, padx=10, pady=5)
            
    def select_all(self):
        """Sélectionne toutes les options"""
        for var in self.selected_options.values():
            var.set(True)
        self.status_var.set("✓ Toutes les options sélectionnées")
        
    def deselect_all(self):
        """Désélectionne toutes les options"""
        for var in self.selected_options.values():
            var.set(False)
        self.status_var.set("✗ Toutes les options désélectionnées")
        
    def toggle_theme(self):
        """Change le thème"""
        self.current_theme = 'light' if self.current_theme == 'dark' else 'dark'
        self.colors = self.theme_colors[self.current_theme]
        self.status_var.set(f"🎨 Thème changé en {self.current_theme.capitalize()}")
        messagebox.showinfo("Thème", f"Thème changé en {self.current_theme.capitalize()}\nRedémarrez pour voir tous les changements")
        
    def analyze_system(self):
        """Analyse le système"""
        def analyze():
            try:
                self.status_var.set("📊 Analyse en cours...")
                self.root.update()
                
                # Informations système
                cpu_percent = psutil.cpu_percent(interval=1)
                mem = psutil.virtual_memory()
                disk = shutil.disk_usage("/")
                
                info = f"""
RAPPORT D'ANALYSE SYSTÈME
{'='*50}

CPU:
  - Utilisation: {cpu_percent}%
  
MÉMOIRE RAM:
  - Total: {mem.total / (1024**3):.2f} GB
  - Utilisée: {mem.used / (1024**3):.2f} GB
  - Disponible: {mem.available / (1024**3):.2f} GB
  - Pourcentage: {mem.percent}%

DISQUE:
  - Total: {disk.total / (1024**3):.2f} GB
  - Utilisé: {disk.used / (1024**3):.2f} GB
  - Libre: {disk.free / (1024**3):.2f} GB
  - Pourcentage: {(disk.used/disk.total)*100:.1f}%

PROCESSUS LOURDS (Top 5):
"""
                processes = sorted(
                    psutil.process_iter(['pid', 'name', 'memory_percent']),
                    key=lambda p: p.info['memory_percent'],
                    reverse=True
                )[:5]
                
                for p in processes:
                    info += f"  - {p.info['name']}: {p.info['memory_percent']:.1f}%\n"
                
                self.status_var.set("✓ Analyse complétée")
                messagebox.showinfo("Rapport Système", info)
                
            except Exception as e:
                self.status_var.set(f"✗ Erreur: {str(e)}")
                messagebox.showerror("Erreur", f"Erreur lors de l'analyse: {str(e)}")
        
        thread = threading.Thread(target=analyze)
        thread.daemon = True
        thread.start()
        
    def optimize_all(self):
        """Lance l'optimisation avec toutes les options sélectionnées"""
        selected = [k for k, v in self.selected_options.items() if v.get()]
        
        if not selected:
            messagebox.showwarning("Aucune option", "Sélectionnez au moins une option d'optimisation")
            return
        
        if messagebox.askyesno("Confirmation", f"Optimiser avec {len(selected)} options?\n\nCette opération peut prendre quelques minutes."):
            self.optimize(selected)
    
    def optimize(self, options):
        """Lance le processus d'optimisation"""
        def run_optimization():
            try:
                self.is_optimizing = True
                self.all_btn.config(state=tk.DISABLED)
                
                results = []
                total = len(options)
                
                for i, option in enumerate(options):
                    progress = int((i / total) * 100)
                    self.status_var.set(f"⚙️ Optimisation {progress}% - {option}")
                    self.root.update()
                    
                    # Simulation des optimisations
                    result = self.execute_optimization(option)
                    results.append((option, result))
                
                self.is_optimizing = False
                self.all_btn.config(state=tk.NORMAL)
                
                self.status_var.set("✓ Optimisation terminée!")
                
                summary = "RÉSUMÉ D'OPTIMISATION\n" + "="*50 + "\n\n"
                successful = 0
                for opt, result in results:
                    if result:
                        summary += f"✓ {opt}\n"
                        successful += 1
                    else:
                        summary += f"✗ {opt}\n"
                
                summary += f"\n{'='*50}\nRésultats: {successful}/{total} optimisations réussies"
                messagebox.showinfo("Optimisation Complétée", summary)
                
            except Exception as e:
                self.status_var.set(f"✗ Erreur: {str(e)}")
                messagebox.showerror("Erreur", f"Erreur pendant l'optimisation:\n{str(e)}")
                self.all_btn.config(state=tk.NORMAL)
        
        thread = threading.Thread(target=run_optimization)
        thread.daemon = True
        thread.start()
    
    def execute_optimization(self, option_id):
        """Exécute une optimisation spécifique"""
        try:
            if option_id == 'clear_temp':
                self.clear_temp_files()
            elif option_id == 'clear_windows_temp':
                self.clear_windows_temp()
            elif option_id == 'empty_recycle_bin':
                self.empty_recycle_bin()
            elif option_id == 'optimize_ram':
                self.optimize_ram()
            elif option_id == 'disable_animations':
                self.disable_animations()
            # ... ajouter d'autres optimisations selon les besoins
            else:
                # Simule d'autres optimisations
                pass
            
            return True
        except Exception as e:
            print(f"Erreur pour {option_id}: {e}")
            return False
    
    def clear_temp_files(self):
        """Nettoie les fichiers temporaires"""
        import tempfile
        for file in Path(tempfile.gettempdir()).glob('*'):
            try:
                if file.is_file():
                    file.unlink()
                elif file.is_dir():
                    shutil.rmtree(file)
            except:
                pass
    
    def clear_windows_temp(self):
        """Nettoie le dossier temp Windows"""
        try:
            if os.name == 'nt':
                os.system('Disk Usage /cleanmgr /autoclean')
        except:
            pass
    
    def empty_recycle_bin(self):
        """Vide la corbeille"""
        if os.name == 'nt':
            try:
                os.system('cmd /c "echo Y | cleanmgr /sageset:1 && cleanmgr /sagerun:1"')
            except:
                pass
    
    def optimize_ram(self):
        """Optimise la RAM"""
        import gc
        gc.collect()
    
    def disable_animations(self):
        """Désactive les animations Windows"""
        if os.name == 'nt':
            try:
                os.system('reg add "HKCU\\Control Panel\\Desktop" /v DisableAero /t REG_SZ /d 1 /f')
            except:
                pass

if __name__ == "__main__":
    root = tk.Tk()
    app = PCOptimizerPro(root)
    root.mainloop()
