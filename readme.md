# Passo a passo para normalizar a estrutura de pastas para um novo estudo no QGIS

## 1.
Pesquisar qual a área de atuação no ponto de interesse através da URL `http://172.25.0.232:8000/api/bdgd/region?geometry=f&poi={lat},{lon}`

## 2.
Baixar o bdgd da área de atuação através da URL `https://www.arcgis.com/sharing/rest/content/items/{bdgd_id}/data` na pasta compartilhada do oneDrive: `https://fontesulenergia-my.sharepoint.com/:f:/g/personal/eric_fontesul_com_br/Ejamp8sqRHpKr5Smnshz04sBo2wKRsrMZXeP_lj9i-esVA?e=7aijwQ`

## 3.
Descompactar a pasta e colocar o prefixo: `bdgd_` na pasta com extensão `.gdb`

## 4.
Criar uma pasta com o nome do cliente em camelCase no seguinte caminho: `\\172.25.0.250\Fontesul\Engenharia\estudosQGIS\{nomeCliente}` com a seguinte estrutura:
  .../nomeCliente/
  ├─ {nomeCliente}.qgz
  ├─ POI_{nomeCliente}.gpkg
  └─ {cod_id_subestação}_{nome_concessionária}.gpkg
onde:
  - `{nomeCliente}.qgz` é o projeto salvo no QGIS
  - `POI_{nomeCliente}.gpkg` é um pacote contendo uma única layer com todos os pontos de interesse deste cliente em específico
  - `{cod_id_subestação}_{nome_concessionária}.gpkg` é um pacote com todas as layers necessárias do bdgd
  
## 5.
Importar, filtrar e exportar todas as camadas necessárias para realizar o estudo, dentro do QGIS. As camadanecessárias são as seguintes:
 - ssdmt
 - unsemt
 - untrat
 - untrmt
 - bar
 - ctmt
 - ucbt
 - ucmt
 - ugbt
 - ugmt
 - segcon
 - crvcrg
Para salvar uma layer no gpkg, deve-se seguir estes passos:
### 5.1: Importar a layer no QGIS
### 5.2: Filtrar pela subestação `"SUB" = '{cod_id_da_subestação}'`
Ps.: segcon e crvcrg não precisam de filtros
### 5.3: Exportar a layer seguindo os seguintes passos
#### 5.3.1: Definir o formato para GeoPackage
#### 5.3.2: Definir o caminho de exportação para `{cod_id_subestação}_{nome_concessionária}.gpkg`
#### 5.3.3: Definir SRC para `EPSG:4674 - SIRGAS 2000`
#### 5.3.4: Definir o nome da coluna de geometria em `Opções de Camada > GEOMETRY_NAME` como `geometry`

## Estrutura completa:
\\172.25.0.250\Fontesul\Engenharia\estudosQGIS\{nomeCliente}/
  ├─ {nomeCliente}.qgz
  ├─ POI_{nomeCliente}.gpkg
  │  └─ ponto_de_interesse
  └─ {cod_id_subestação}_{nome_concessionária}.gpkg
     ├─ ssdmt
     ├─ unsemt
     ├─ untrat
     ├─ untrmt
     ├─ bar
     ├─ ctmt
     ├─ ucbt
     ├─ ucmt
     ├─ ugbt
     └─ ugmt