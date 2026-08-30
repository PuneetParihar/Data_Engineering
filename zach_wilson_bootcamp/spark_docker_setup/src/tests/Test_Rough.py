##################################################
## conftest code

'''import pytest
from pyspark.sql import SparkSession

@pytest.fixture(scope='session')
def spark():
    return SparkSession.builder\
    .master('local')\
    .appName('chispa')\
    .getOrCreate()'''
##################################################

from chispa.dataframe_comparer import *
from ..jobs.Rough import max_game_team

from collections import namedtuple

Test_data_df = namedtuple("player_gamertag","did_win","name")

Test_data_input = [Test_data_df("taterbase",1,"TB"),
Test_data_df("SuPeRSaYaInG0D",0,"SP"),
Test_data_df("taterbase",1,"TB"),
Test_data_df("taterbase",0,"TB"),
Test_data_df("SuPeRSaYaInG0D",1,"SP"),
Test_data_df("EcZachly",1,"EZ")]

input_data = spark.createDataFrame(Test_data_input)
expected_values = "taterbase"

assert_df_equality(input_data,expected_values)
