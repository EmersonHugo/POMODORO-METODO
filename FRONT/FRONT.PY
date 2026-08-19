import customtkinter as ctk
import time
import winsound
import os

# Pega o caminho exato da pasta onde o FRONT.PY está salvo:
PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
CAMINHO_SOM = os.path.join(PASTA_ATUAL, 'alarme.wav')

# Configuração do tema da janela
ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('blue')

# Criação da janela principal
app = ctk.CTk()
app.title('Pomodoro Timer')
app.geometry('400x500')

# Variáveis para guardar o tempo e o estado
agora = 0
estudando = False

# --- FUNÇÃO QUE AVISA O FIM DO DESCANSO ---
def fim_do_descanso():
    texto_status.configure(text='🔔 O descanso acabou!\nHora de voltar a estudar!')
    
    # Toca o SEU som convertido em LOOP contínuo
    try:
        winsound.PlaySound(CAMINHO_SOM, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)
    except Exception as e:
        print('Erro ao tocar o áudio:', e)

# --- FUNÇÃO DO BOTÃO ---
def acao_botao():
    global agora, estudando
    
    # Parar o som do alarme assim que clicar no botão!
    winsound.PlaySound(None, winsound.SND_PURGE)
    
    if not estudando:
        # COMEÇAR A ESTUDAR
        agora = time.time()
        estudando = True
        botao.configure(text='Parar Estudo', fg_color='red')
        texto_status.configure(text='📚 Foco total! Estudando...')
    else:
        # PARAR DE ESTUDAR
        depois = time.time()
        estudando = False
        
        # Cálculos
        tempo_segundos = depois - agora
        tempo_minutos = round(tempo_segundos / 60, 1)
        tempo_descanso = round(tempo_minutos / 5, 1)
        
        # Atualizar a tela
        botao.configure(text='Iniciar Novo Estudo', fg_color='#1f538d')
        texto_status.configure(text=f'Estudou por {tempo_minutos} min!\nDescansando por {tempo_descanso} min...')

        # Agenda o aviso e o som no final do descanso
        tempo_ms = int(tempo_descanso * 60 * 1000)
        app.after(tempo_ms, fim_do_descanso)

# --- ELEMENTOS VISUAIS ---
titulo = ctk.CTkLabel(app, text='Pomodoro Timer', font=('Arial', 24, 'bold'))
titulo.pack(pady=20)

texto_status = ctk.CTkLabel(app, text='Clique abaixo para começar!', font=('Arial', 16))
texto_status.pack(pady=20)

botao = ctk.CTkButton(app, text='Iniciar Estudo', font=('Arial', 16), command=acao_botao)
botao.pack(pady=20)

app.mainloop()