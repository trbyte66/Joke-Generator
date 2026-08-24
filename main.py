#!/usr/bin/env python3
"""
Joke Generator Application
A simple GUI application to fetch and display random jokes from an external API
"""

import tkinter as tk
from tkinter import messagebox, scrolledtext
import requests
import threading

class JokeGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("😂 Joke Generator")
        self.root.geometry("600x500")
        self.root.configure(bg="#2c3e50")
        
        # Configure style
        self.bg_color = "#2c3e50"
        self.fg_color = "#ecf0f1"
        self.button_color = "#3498db"
        self.button_hover = "#2980b9"
        
        self.setup_ui()
        self.current_joke = None
        
    def setup_ui(self):
        """Setup the user interface"""
        
        # Title Label
        title_label = tk.Label(
            self.root,
            text="😂 Random Joke Generator 😂",
            font=("Arial", 20, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        title_label.pack(pady=20)
        
        # Subtitle
        subtitle_label = tk.Label(
            self.root,
            text="Click the button below to get a random joke!",
            font=("Arial", 10),
            bg=self.bg_color,
            fg="#bdc3c7"
        )
        subtitle_label.pack(pady=5)
        
        # Joke Display Area
        self.joke_text = scrolledtext.ScrolledText(
            self.root,
            height=12,
            width=70,
            font=("Arial", 11),
            bg="#34495e",
            fg=self.fg_color,
            wrap=tk.WORD,
            padx=10,
            pady=10
        )
        self.joke_text.pack(pady=15, padx=10)
        self.joke_text.config(state=tk.DISABLED)
        
        # Button Frame
        button_frame = tk.Frame(self.root, bg=self.bg_color)
        button_frame.pack(pady=10)
        
        # Get Joke Button
        get_joke_btn = tk.Button(
            button_frame,
            text="🎲 Get Joke",
            font=("Arial", 12, "bold"),
            bg=self.button_color,
            fg="white",
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.fetch_joke_thread
        )
        get_joke_btn.grid(row=0, column=0, padx=5)
        
        # Copy Button
        copy_btn = tk.Button(
            button_frame,
            text="📋 Copy",
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.copy_joke
        )
        copy_btn.grid(row=0, column=1, padx=5)
        
        # Clear Button
        clear_btn = tk.Button(
            button_frame,
            text="🗑️ Clear",
            font=("Arial", 12, "bold"),
            bg="#e74c3c",
            fg="white",
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.clear_joke
        )
        clear_btn.grid(row=0, column=2, padx=5)
        
        # Status Label
        self.status_label = tk.Label(
            self.root,
            text="Ready",
            font=("Arial", 9),
            bg=self.bg_color,
            fg="#95a5a6"
        )
        self.status_label.pack(pady=5)
    
    def fetch_joke_thread(self):
        """Fetch joke in a separate thread to prevent UI freezing"""
        thread = threading.Thread(target=self.fetch_joke)
        thread.daemon = True
        thread.start()
    
    def fetch_joke(self):
        """Fetch a random joke from the API"""
        try:
            self.update_status("Loading joke...")
            self.root.after(0, self.disable_buttons)
            
            # API endpoint for jokes
            url = "https://api.jokes.one/joke"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                joke = data['contents']['jokes'][0]['joke']
                self.current_joke = joke
                self.display_joke(joke)
                self.update_status("✓ Joke loaded successfully!")
            else:
                self.show_error(f"API Error: {response.status_code}")
                self.update_status("Error loading joke")
        
        except requests.exceptions.Timeout:
            self.show_error("Connection timeout! Please try again.")
            self.update_status("Timeout error")
        except requests.exceptions.ConnectionError:
            self.show_error("No internet connection! Please check your connection.")
            self.update_status("Connection error")
        except Exception as e:
            self.show_error(f"Error: {str(e)}")
            self.update_status("Error occurred")
        
        finally:
            self.root.after(0, self.enable_buttons)
    
    def display_joke(self, joke):
        """Display the joke in the text area"""
        self.joke_text.config(state=tk.NORMAL)
        self.joke_text.delete(1.0, tk.END)
        self.joke_text.insert(tk.END, joke)
        self.joke_text.config(state=tk.DISABLED)
    
    def copy_joke(self):
        """Copy the current joke to clipboard"""
        if self.current_joke:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.current_joke)
            self.update_status("✓ Joke copied to clipboard!")
            messagebox.showinfo("Success", "Joke copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No joke to copy! Please get a joke first.")
    
    def clear_joke(self):
        """Clear the joke display"""
        self.joke_text.config(state=tk.NORMAL)
        self.joke_text.delete(1.0, tk.END)
        self.joke_text.config(state=tk.DISABLED)
        self.current_joke = None
        self.update_status("Cleared")
    
    def update_status(self, message):
        """Update the status label"""
        self.root.after(0, lambda: self.status_label.config(text=message))
    
    def disable_buttons(self):
        """Disable buttons while loading"""
        for widget in self.root.winfo_children():
            if isinstance(widget, tk.Button):
                widget.config(state=tk.DISABLED)
            elif isinstance(widget, tk.Frame):
                for child in widget.winfo_children():
                    if isinstance(child, tk.Button):
                        child.config(state=tk.DISABLED)
    
    def enable_buttons(self):
        """Enable buttons after loading"""
        for widget in self.root.winfo_children():
            if isinstance(widget, tk.Button):
                widget.config(state=tk.NORMAL)
            elif isinstance(widget, tk.Frame):
                for child in widget.winfo_children():
                    if isinstance(child, tk.Button):
                        child.config(state=tk.NORMAL)
    
    def show_error(self, message):
        """Show error message"""
        self.root.after(0, lambda: messagebox.showerror("Error", message))


def main():
    root = tk.Tk()
    app = JokeGenerator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
