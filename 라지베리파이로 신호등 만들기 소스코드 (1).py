from gpiozeroimport LED         # ‘gpiozero’ 라이브러리에서‘LED’  클래스를가져옴
from time import sleep           # ‘time’ 라이브러리에서‘sleep’ 함수를가져옴

carLedRed = 2                     
carLedYellow= 3                  
carLedGreen = 4                 
humanLedRed  = 20           
humanLedGreen = 21       
                                          #각 LED를 GPIO 핀 번호로 설정하여 객체 생성
carLedRed = LED(2)               #차량용 빨간불 (GPIO 2번)
carLedYellow = LED(3)           #차량용 노란불 (GPIO 3번)
carLedGreen = LED(4)            #차량용 초록불 (GPIO 4번)
humanLedRed = LED(20)       #보행자용 빨간불 (GPIO 20번)
humanLedGreen = LED(21)    #보행자용 초록불 (GPIO 21번)

try:                             # 무한 반복 시작 (신호등 계속 동작)
while 1:                   #  차량: 초록불 / 사람: 빨간불
carLedRed.value =0                   # 차량용 빨간불 OFF
carLedYellow.value =0               # 차량용 노란불 OFF
carLedGreen.value =1               # 차량용 초록불 ON
humanLedRed.value =1            # 보행자용 빨간불 ON
humanLedGreen.value =0         # 차량용 초록불 OFF
sleep(3.0)                          # 3초 대기        # 차량: 노란불 / 사람: 빨간불
carLedRed.value =0                 # 차량용 빨간불 OFF
carLedYellow.value =1             # 차량용 노란불 ON
carLedGreen.value =0              # 차량용 초록불 OFF
humanLedRed.value =1           # 보행자용 빨간불 ON
humanLedGreen.value =0        # 보행자용 초록불 OFF
sleep(1.0)                         # 3초 대기        # 차량: 빨간불 / 사람: 초록불
carLedRed.value =1                # 차량용 빨간불 ON
carLedYellow.value=0             # 차량용 노란불 OFF
carLedGreen.value=0             # 차량용 초록불 OFF
humanLedRed.value=0          # 보행자용 빨간불 OFF
humanLedGreen.value=1       # 보행자용 초록불 ON
sleep(3.0)                         # 3초 대기 

except KeyboardInterrupt:       # Ctrl + C를 눌러 프로그램 종료 시 실행되는 부분
pass                   # 사용자가Ctrl + C를누르면루프가중단되고코드실행이종료됨

carLedRed.value=0               # 차량용 빨간불 끄기
carLedYellow.value=0           # 차량용 노란불 끄기
carLedGreen.value=0            # 차량용 초록불 끄기
humanLedRed.value=0         # 보행자용 빨간불 끄기
humanLedGreen.value=0      # 보행자용 초록불 끄기
