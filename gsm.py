import uping
hostname = "www.baidu.com"
def ping_server():
    n_trans, n_recv= uping.ping(hostname)
    print(f"{n_trans} packets transmitted" )
    print(f"{n_recv} packets received" )

    if  n_recv== n_trans:
      print(f"{hostname} is up!")
    else:
      print(f"{hostname} is down!")
