from nucleoA import energias
for rama in ["imagenes", "principal"]:
    for eta in [0.1, 0.01, 1e-4]:
        e0 = energias(eta, 0, rama); e1 = energias(eta, 1, rama, k=1)
        print(f"{rama:9s} eta={eta:g}: E00={e0[0]:.5f} E10={e0[1]:.5f} E20={e0[2]:.5f}  E11={e1[0]:.5f}  apertura l=1: {e0[1]-e1[0]:.4f}")
