# Homework Assignment 1
##Requirements
    xlrd

##Prodecure
    Extract:
        -> We will be exctracting 5 diferents datasets to prepare in the datawarehouse for a possible analyis if Happines is correlated to GDP growth, and how immigration and gouverment expendure play a role on that.
        :Datasets
            GDP: 
                Usage for dowloading xls file as csv with extract_GDP.py:  
                    python extract_scripts/extract_GDP.py https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.KD.ZG?downloadformat=excel ex_files/GDP.csv

            Unemployment: 
                Usage for dowloading xls file as csv with extract_unemployment.py:
                    python extract_scripts/extract_unemployment.py https://api.worldbank.org/v2/en/indicator/SL.UEM.TOTL.NE.ZS?downloadformat=excel ex_files/UNEMPLOYMENT.csv

            Expenditure on Education: 
                Usage for dowloading xls file as csv with extract_educationpay.py:
                    python extract_scripts/extract_educationpay.py https://api.worldbank.org/v2/en/indicator/SE.XPD.TOTL.GB.ZS?downloadformat=excel ex_files/EDUCATION.csv

            Happines: 
                Usage for dowloading zip file with csv with extract_GDP.py:
                    python extract_scripts/extract_happines.py "https://storage.googleapis.com/kaggle-data-sets/2895961/4992777/bundle/archive.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=gcp-kaggle-com%40kaggle-161607.iam.gserviceaccount.com%2F20250326%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20250326T080356Z&X-Goog-Expires=259200&X-Goog-SignedHeaders=host&X-Goog-Signature=767505e74e7a1b6d88367e3e51a39a9dc4a6cbc4d7023f062ce26b57e84f656b5210384b4d15369e2caa09268c57dd71e9b9058cd7f84609ad68e53c562963a9b188ca2cd733d3b8693269dfe385e26f715fc0e103c217a7e2e95826633df089e904b661c2b9dd45511aaf43c626ed78f3e45908d5642a0590f03bebdb0ed6aba913bd2e332b12b252a596c81014e67d122bf426d00596f324221cf57e4f04cb714f832a18db757b6edde69e9529f70212ce8bce4b83235c95f2477cb8268a91614d18d377d911be974cca46715afe82b96ecab17673bdc61ed2ed9ecc716b87984a40020c84bee5c26b31774f85b443d2b528d1521899f970cccb9fa79167ff" ex_files/HAPPINES.csv

            Immigration (web scrapping):  
                Usage for dowloading html file as csv with extract_GDP.py using web scrapping: 
                    python extract_scripts/extract_immigration.py https://en.wikipedia.org/wiki/List_of_sovereign_states_by_immigrant_and_emigrant_population ex_files/IMMIGRATION.csv
    
    Transform:
        In total we use seven types of transformations (join, drop, sort, rename, round, project, filter) applied various times in diffrents contexts. The python scripts can be executed in the following way and order to understand these:
            -> transform_worldbank.py 
                Uses two transformations: rename and round to adapt the extracted datasets GDP.csv, EDUCATION.csv and UNEMPLOYMENT.csv, as their all have the same format as they come from the same dataset online page: worldbank.org
                Usage:
                    python transform_scripts/transform_worldbank.py ex_files/GDP.csv tr_files/trGDP.csv
                    python transform_scripts/transform_worldbank.py ex_files/EDUCATION.csv tr_files/trEDUCATION.csv
                    python transform_scripts/transform_worldbank.py ex_files/UNEMPLOYMENT.csv tr_files/trUNEMPLOYMENT.csv
            -> transform_immigration.py
                Uses two transformation: projection and rename to adapt the extracted dataset IMMIGRATION.csv
                Usage:
                    python transform_scripts/transform_immigration.py ex_files/IMMIGRATION.csv tr_files/trIMMIGRATION.csv
            -> transform_happines.py
                Uses three transormations: sorting, rename, and round to adapt the extracted dataset HAPPINES.csv
                Usage:
                    python transform_scripts/transform_happines.py ex_files/HAPPINES.csv tr_files/trHAPPINES.csv
            -> transform_joinall.py
                Uses two transformations: drop and join, to sum up all transformed datasets to create the fact table. 
                Usage:
                    python transform_scripts/transform_joinall.py tr_files/all.txt res_files/joined_facttable.csv
            -> transform_dimtable.py
                Uses two transformations: projection and filter, to create the dimension table
                Usage: 
                    python transform_scripts/transform_dimtable.py tr_files/trGDP.csv res_files/joined_facttable.csv res_files/dimtable.csv


        
