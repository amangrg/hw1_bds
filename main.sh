# 0) Clean up the Zone.Identifier sidecars (once)
find . -name '*:Zone.Identifier' -print0 | xargs -0 rm -f

# 1) Make scripts executable
chmod +x run_wc_sizes.sh run_df_pairs.sh run_df_inmapper.sh

# 2) Run (HDFS NameNode/YARN must be up)
./run_wc_sizes.sh
./run_df_pairs.sh
