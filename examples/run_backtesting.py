# ============================================================================
# EXEMPLO: EXECUÇÃO DO PIPELINE DE BACKTESTING
# ============================================================================
# Este script demonstra como executar o pipeline de backtesting
# após o treinamento dos modelos de ML.
# ============================================================================

from pyspark.sql import SparkSession

# Importar o módulo de backtesting
# Em um ambiente real, você importaria do pacote instalado ou do caminho do projeto
# from src.backtesting_post_processing import gerar_backtesting_completo, ConfigBacktesting

def main():
    """
    Função principal para executar o pipeline de backtesting.
    """
    
    print("=" * 80)
    print("INICIANDO PIPELINE DE BACKTESTING")
    print("=" * 80)
    
    # 1. Inicializar SparkSession
    # Em um ambiente Databricks, a sessão já estará disponível
    spark = SparkSession.builder \
        .appName("Healthcare Claims ML Backtesting") \
        .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
        .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog") \
        .getOrCreate()
    
    print("✅ SparkSession inicializada")
    
    # 2. Configurar parâmetros
    # Ajuste esses valores conforme seu ambiente
    config = {
        "EMPRESA": "SUA_EMPRESA",
        "CATALOG": "seu_catalog",
        "SCHEMA_PREDICTIVE": "predictive_model",
        "SCHEMA_CLAIMS": "claims",
        "MESES_BACKTESTING": 6,  # Últimos 6 meses para análise
        "SEED": 42
    }
    
    print(f"📋 Configurações: {config}")
    
    # 3. Executar backtesting
    # Em um ambiente real, você chamaria a função do módulo
    # df_detalhado, df_consolidado = gerar_backtesting_completo(spark, config)
    
    print("\n⚠️  Este é um exemplo. Para executar o backtesting real:")
    print("    1. Configure as variáveis de ambiente")
    print("    2. Execute o script src/02_backtesting_post_processing.py")
    print("    3. Verifique as tabelas geradas no Unity Catalog")
    
    # 4. Exemplo de consulta às tabelas geradas
    print("\n📊 Exemplo de consultas SQL após a execução:")
    print("""
    -- Consultar tabela detalhada (todos os modelos)
    SELECT * FROM seu_catalog.claims.claims_backtesting_detalhado_sua_empresa
    WHERE acuracia_treino > 80
    ORDER BY data_referencia DESC;
    
    -- Consultar tabela consolidada (melhor modelo por usuário)
    SELECT 
        melhor_modelo,
        COUNT(*) as qtd_usuarios,
        AVG(acuracia_treino) as acuracia_media
    FROM seu_catalog.claims.claims_backtesting_consolidado_sua_empresa
    GROUP BY melhor_modelo
    ORDER BY qtd_usuarios DESC;
    
    -- Análise temporal de acurácia
    SELECT 
        mes_ano,
        AVG(acuracia_treino) as acuracia_treino_media,
        AVG(acuracia_predicao) as acuracia_predicao_media
    FROM seu_catalog.claims.claims_backtesting_detalhado_sua_empresa
    GROUP BY mes_ano
    ORDER BY mes_ano;
    """)
    
    print("\n" + "=" * 80)
    print("EXEMPLO FINALIZADO")
    print("=" * 80)

if __name__ == "__main__":
    main()
