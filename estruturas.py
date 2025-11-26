class Produto:
    def __init__(self, codigo, nome, preco):
        self.codigo = codigo
        self.nome = nome
        self.preco = preco

    def __eq__(self, outro):
        if isinstance(outro, Produto):
            return self.codigo == outro.codigo
        return False

# Criar objetos
p1 = Produto(1, "Café", 10.00)
p2 = Produto(1, "Café Premium", 15.00)  # Mesmo código, nome e preço diferentes
p3 = Produto(2, "Leite", 6.00)          # Código diferente

print("=== COMPARAÇÕES COM OPERADOR == (usa __eq__) ===")
print(f"p1 == p2: {p1 == p2}")  # True - porque têm o mesmo código
print(f"p1 == p3: {p1 == p3}")  # False - porque têm códigos diferentes

print("\n=== COMPARAÇÕES COM FUNÇÃO id() ===")
print(f"id(p1): {id(p1)}")
print(f"id(p2): {id(p2)}")
print(f"id(p3): {id(p3)}")

print("\n=== COMPARAÇÕES COM OPERADOR is ===")
print(f"p1 is p2: {p1 is p2}")  # False - não são o mesmo objeto na memória
print(f"p1 is p3: {p1 is p3}")  # False - não são o mesmo objeto na memória

print("\n=== EXPLICAÇÃO ===")
print("""
1. OPERADOR == (igualdade):
   - Usa o método __eq__ que implementamos
   - Dois produtos são considerados iguais se tiverem o mesmo código
   - p1 == p2 → True (mesmo código 1)
   - p1 == p3 → False (códigos diferentes)

2. FUNÇÃO id():
   - Retorna o identificador único do objeto na memória
   - Cada objeto criado com 'new' tem um id diferente
   - Mostra que p1, p2 e p3 são objetos distintos na memória

3. OPERADOR is (identidade):
   - Verifica se duas variáveis referenciam o MESMO objeto na memória
   - p1 is p2 → False (são objetos diferentes, mesmo que "iguais" pelo __eq__)
   - p1 is p3 → False (objetos completamente diferentes)
""")

# Demonstração adicional
print("\n=== DEMONSTRAÇÃO ADICIONAL ===")
p4 = p1  # p4 agora referencia o MESMO objeto que p1
print(f"p4 = p1 (atribuição direta)")
print(f"p1 is p4: {p1 is p4}")    # True - são o mesmo objeto
print(f"p1 == p4: {p1 == p4}")    # True - e também são iguais pelo __eq__
print(f"id(p1): {id(p1)}, id(p4): {id(p4)}")  # Mesmo id