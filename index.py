import pandas as pd
import matplotlib.pyplot as plt

# Carrega os dados da planilha Excel
base = pd.read_excel('vendas_janeiro.xlsx')

# Exibe as 10 primeiras linhas do DataFrame
print(base.head(10))

# Verifica se há valores ausentes no DataFrame
print(base.isnull())

# Exibe os tipos de dados de cada coluna
print(base.dtypes)

# Padroniza a coluna 'Vendedor' para letras maiúsculas e remove espaços em branco antes/depois
base['Vendedor'] = base['Vendedor'].str.upper().str.strip()

# Calcula a média da coluna 'Valor Da Venda' para cada vendedor
media_vendedor = base.groupby('Vendedor')['Valor Da Venda'].mean()

# Exibe a média de 'Valor Da Venda' por vendedor
print(media_vendedor)

# Obtém o índice da maior venda registrada
indice_max = base['Valor Da Venda'].idxmax()

# Obtém a linha correspondente à maior venda
row_max = base.loc[indice_max]

# Exibe o vendedor com a maior venda e o valor correspondente
print(f'Vendedor com maior venda: {row_max["Vendedor"]}, Valor: {row_max["Valor Da Venda"]}')

# Cria uma nova coluna com 5% do valor da venda
base['5$ V/V'] = base['Valor Da Venda'] * 0.05

# Exibe as 10 primeiras linhas do DataFrame com a nova coluna
print(base.head(10))

# Cria uma nova coluna com o valor da venda dividido por 60 (R$ por segundo)
base['R$ por segundo'] = base['Valor Da Venda'] / 60

# Exibe as 10 primeiras linhas do DataFrame com a nova coluna
print(base.head(10))

# Ordena o DataFrame pelo valor da venda em ordem decrescente
base = base.sort_values(by='Valor Da Venda', ascending=False)

# Filtra e exibe os vendedores com atendimentos superiores a 300 segundos
print(base[base['Tempo de Atendimento (min)'] * 60 > 300]['Vendedor'])

base.to_excel('vendas_janeiro_modificado.xlsx', index=False)  # Salva o DataFrame modificado em um novo arquivo Excel


# Parte do matplotlib para visualização

plt.bar(base['Vendedor'], base['Valor Da Venda']) # Cria um gráfico de barras com os vendedores no eixo x e o valor da venda no eixo y

# Adiciona títulos e rótulos
plt.title('Valor da Venda por Vendedor') # Adiciona um título ao gráfico
plt.xlabel('Vendedor') # Adiciona um rótulo ao eixo x
plt.ylabel('Valor da Venda') # Adiciona um rótulo ao eixo y

# plt.savefig("meu_grafico_tabela.png")
# Exibe o gráfico
plt.show()

# Exemplo de gráfico de pizza

labels = base['Forma de Pagamento'].value_counts().index # Obtém os rótulos únicos de 'Formas De Pagamento'
sizes = base['Forma de Pagamento'].value_counts().values # Obtém os valores correspondentes a cada rótulo

colors = ['gold', 'yellowgreen', 'lightcoral', 'lightskyblue'] # Define as cores para cada fatia do gráfico de pizza
explode = (0.1, 0, 0, 0)  # Explode a primeira fatia
plt.pie(sizes, explode=(0.1, 0, 0, 0), labels=labels, colors=colors,
        autopct='%1.1f%%', shadow=True, startangle=140)
plt.title('Gráfico de Pizza de Exemplo')  # Adiciona um título ao gráfico
# Garante que o gráfico seja um círculo perfeito
plt.axis('equal')  
# plt.savefig("meu_grafico_pizza.png")
plt.show()  # Exibe o gráfico de pizza

x = base['Valor Da Venda'] # Define os valores de x como a coluna 'Valor Da Venda'
y = base['Tempo de Atendimento (min)']  # Define os valores de y como a coluna 'Tempo de Atendimento (min)'

plt.plot(x, y) # Cria um gráfico de linha com 'Valor Da Venda' no eixo x e 'Tempo de Atendimento (min)' no eixo y

plt.xlabel('Valor Da Venda')  # Adiciona um rótulo ao eixo x
plt.ylabel('Tempo de Atendimento (min)') # Adiciona um rótulo ao eixo y
plt.title('Gráfico de Linha: Valor da Venda vs Tempo de Atendimento')  # Adiciona um título ao gráfico
# plt.savefig("meu_grafico_linha.png")
plt.show()  # Exibe o gráfico de linha

plt.scatter(x, y)  # Cria um gráfico de dispersão com 'Valor Da Venda' no eixo x e 'Tempo de Atendimento (min)' no eixo y

# Adiciona título e rótulos aos eixos
plt.title("Gráfico de Dispersão")
plt.xlabel("Valor Da Venda")
plt.ylabel("Tempo de Atendimento (min)")
# plt.savefig("meu_grafico_scatter.png")

# Mostra o gráfico
plt.show()