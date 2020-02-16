import qiskit

def get_challenge():
    pass


def get_response():
    pass


def receive_input():
    recv_str = input()
    n = int(recv_str, 16)
    return n


def expand_input(n,nb=2):
    return ('{{:0{}b}}'.format(nb)).format(n)[:nb]


def create_qubits(qubit_config):
    q = qiskit.QuantumRegister(9*len(qubit_config))
    for j,c in enumerate(qubit_config):
        if c=='1':
            q[9*j].x()

        q[9*j+3].cx(q[9*j])
        q[9*j+6].cx(q[9*j])
        q[9*j].h()
        q[9*j+3].h()
        q[9*j+6].h()
        q[9*j+1].cx(q[9*j])
        q[9*j+2].cx(q[9*j])
        q[9*j+4].cx(q[9*j+3])
        q[9*j+5].cx(q[9*j+3])
        q[9*j+7].cx(q[9*j+6])
        q[9*j+8].cx(q[9*j+6])

    return q


def send_qubits():
    pass


def main():
    get_challenge()
    for _ in range(4):
        received_passwd = receive_input()
        qubit_config = expand_input(received_passwd)
        qubits = create_qubits(qubit_config)
        send_qubits(qubits)
        get_response()


if __name__=='__main__':
    main()
