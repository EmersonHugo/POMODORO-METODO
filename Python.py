import time

# PUXA O TEMPO DO PROPRIO COMPUTADOR
while True:
    input('Mande OK para começar a estudar: ')
    agora = time.time()

    input('Mande OK para parar de estudar: ')
    depois = time.time()

    # Cálculos
    tempo_segundos = depois - agora
    tempo_minutos = round(tempo_segundos / 60, 1)
    tempo_descanso = round(tempo_minutos / 5, 1)

    # Mostrar resultados
    print('Você estudou por:', tempo_minutos, 'minutos')
    print('Tempo de descanso:', tempo_descanso, 'minutos')

    # TEMPO DE DESCANSO
    print('Aproveite seu descanso...')
    
    time.sleep(tempo_descanso * 60)
    print('O descanso acabou! Hora de voltar a estudar!\n')