def decodificar(codigo):
    partes = codigo.strip().upper().split("-")

    if len(partes) != 5:
        return {"erro": "Formato esperado: EX-MATERIAL-COR-ESPESSURA-DIMENSOES"}

    prefixo, material, cor, espessura, dimensoes = partes

    return {
        "codigo": codigo.strip().upper(),
        "material": material,
        "cor_ou_carga": cor,
        "espessura_mm": int(espessura),
        "dimensoes": dimensoes.replace("X", " x ") + " mm",
    }


if __name__ == "__main__":
    exemplo = "EX-PEAD-NAT-10-1000X2000"
    print(decodificar(exemplo))
