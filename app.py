import customtkinter as ctk
from PIL import Image, ImageTk

# Configuração do tema e cores
ctk.set_appearance_mode("light")  # Modo claro
ctk.set_default_color_theme("green")  # Tema padrão (pode ser alterado)

# Criação da janela principal
app = ctk.CTk()
app.geometry("400x400")  # Define o tamanho da janela
app.title("Botão com ícones") # Define o título da janela
app.configure(bg="#FFDAB9")  # Define a cor de fundo (laranja claro - Peach Puff)


try:
    envelop_path = "assets/envelope.png"
    icon_envelop = ctk.CTkImage(Image.open(envelop_path), size=(20, 20))
except FileNotFoundError:
    print("Error: icon_envelop Não encontrado. Por favor verifique o caminho do ícone.")

# Botão com ícone
envelop_button = ctk.CTkButton(
    master=app,
    text="Envelope",
    image=icon_envelop,
    compound="left",
    fg_color="#FFA07A",  # Cor de fundo do botão (laranja claro)
    hover_color="#FF7F50",  # Cor ao passar o mouse (coral)
    text_color="white",  # Cor do texto
    width=200,  # Largura do botão
    height=60,  # Altura do botão
    font=("Arial", 16, "bold")  # Fonte maior e em negrito
)
envelop_button.pack(pady=0, padx=0, expand=True)

app.mainloop()
