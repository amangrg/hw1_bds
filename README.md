# Hadoop Streaming Mappers/Reducers (Newsgroups + WordCount)

Files included:
- WordCount: `wc_mapper.py`, `wc_reducer.py`
- DF Top-30 (Impl-1, pairs): `df1_pairs_mapper.py`, `df1_pairs_reducer.py`, plus stage-2 `df2_passthrough.py`, `df2_top30_reducer.py`
- DF Top-30 (Impl-2, in-mapper): `df1_inmapper_mapper.py`, `df1_inmapper_reducer.py`, plus stage-2 scripts
- Optional doc-key variant: `df_dockey_mapper.py`, `df_dockey_reducer_perdoc_dedup.py`

## Quick start
```bash
chmod +x *.py
export STREAM_JAR=$(find "$HADOOP_HOME/share/hadoop/tools/lib" -name 'hadoop-streaming-*.jar' | head -n1)
```

### WordCount (512MB example)
```bash
hdfs dfs -rm -r -f /out/wc_512m
hadoop jar "$STREAM_JAR"   -input  /data/wc/wc_512MB.txt   -output /out/wc_512m   -mapper  wc_mapper.py   -reducer wc_reducer.py   -combiner wc_reducer.py   -file wc_mapper.py -file wc_reducer.py   -numReduceTasks 4
```

### DF Top-30 — Impl-1 (pairs), 1000 files
```bash
hdfs dfs -rm -r -f /out/df_pairs_1000 /out/top30_pairs_1000
hadoop jar "$STREAM_JAR"   -input  /data/newsgroups/n1000/*   -output /out/df_pairs_1000   -mapper  df1_pairs_mapper.py   -reducer df1_pairs_reducer.py   -file df1_pairs_mapper.py -file df1_pairs_reducer.py   -numReduceTasks 4
hadoop jar "$STREAM_JAR"   -input  /out/df_pairs_1000/part-*   -output /out/top30_pairs_1000   -mapper  df2_passthrough.py   -reducer df2_top30_reducer.py   -file df2_passthrough.py -file df2_top30_reducer.py   -numReduceTasks 1
```

### DF Top-30 — Impl-2 (in-mapper), 1000 files
```bash
hdfs dfs -rm -r -f /out/df_inmap_1000 /out/top30_inmap_1000
hadoop jar "$STREAM_JAR"   -input  /data/newsgroups/n1000/*   -output /out/df_inmap_1000   -mapper  df1_inmapper_mapper.py   -reducer df1_inmapper_reducer.py   -file df1_inmapper_mapper.py -file df1_inmapper_reducer.py   -numReduceTasks 4
hadoop jar "$STREAM_JAR"   -input  /out/df_inmap_1000/part-*   -output /out/top30_inmap_1000   -mapper  df2_passthrough.py   -reducer df2_top30_reducer.py   -file df2_passthrough.py -file df2_top30_reducer.py   -numReduceTasks 1
```
