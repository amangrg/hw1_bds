# run_df_inmapper.sh
#!/usr/bin/env bash
set -euo pipefail

STREAM_JAR="${STREAM_JAR:-$(find "${HADOOP_HOME:-/opt/hadoop/current}"/share/hadoop/tools/lib -name 'hadoop-streaming-*.jar' | head -n1)}"
[[ -n "$STREAM_JAR" && -f "$STREAM_JAR" ]] || { echo "Streaming jar not found"; exit 1; }

CODEC="${CODEC:-org.apache.hadoop.io.compress.GzipCodec}"   # or Snappy
CORES=$( (command -v nproc >/dev/null && nproc) || (sysctl -n hw.ncpu 2>/dev/null) || echo 4 )
RPAR=$(( CORES > 8 ? 8 : CORES ))

SPLIT_100="${SPLIT_100:-16}"
SPLIT_1000="${SPLIT_1000:-8}"
SPLIT_5000="${SPLIT_5000:-32}"
SPLIT_10000="${SPLIT_10000:-64}"

run_inmap() {
  local N="$1" IN="$2" R1="${3:-$RPAR}" SPLIT_MB="${4:-16}"
  local OUT1="/out/df_inmap_${N}"
  local OUT2="/out/top30_inmap_${N}"
  local SPLIT=$(( SPLIT_MB*1024*1024 ))

  echo "==> DF In-Mapper N=$N  reducers=$R1  split=${SPLIT_MB}MB"
  hdfs dfs -rm -r -f "$OUT1" "$OUT2" >/dev/null 2>&1 || true

  # Stage 1: per-doc unique words -> (word,1) once per doc
  hadoop jar "$STREAM_JAR" \
    -input "$IN"/* \
    -output "$OUT1" \
    -mapper  df1_inmapper_mapper.py \
    -reducer df1_inmapper_reducer.py \
    -file df1_inmapper_mapper.py -file df1_inmapper_reducer.py \
    -numReduceTasks "$R1" \
    -cmdenv LC_ALL=C.UTF-8 -cmdenv LANG=C.UTF-8 -cmdenv PYTHONIOENCODING=UTF-8 \
    -jobconf mapred.max.split.size="$SPLIT" \
    -jobconf mapred.min.split.size.per.node="$SPLIT" \
    -jobconf mapred.min.split.size.per.rack="$SPLIT" \
    -jobconf mapreduce.map.output.compress=true \
    -jobconf mapreduce.map.output.compress.codec="$CODEC" \
    -jobconf mapred.compress.map.output=true \
    -jobconf mapred.map.output.compression.codec="$CODEC"

  # Stage 2: sum + global top-30 (single reducer)
  hadoop jar "$STREAM_JAR" \
    -input "$OUT1"/part-* \
    -output "$OUT2" \
    -mapper  df2_passthrough.py \
    -reducer df2_top30_reducer.py \
    -file df2_passthrough.py -file df2_top30_reducer.py \
    -numReduceTasks 1 \
    -cmdenv LC_ALL=C.UTF-8 -cmdenv LANG=C.UTF-8 -cmdenv PYTHONIOENCODING=UTF-8

  hdfs dfs -cat "$OUT2/part-00000" | sed -n '1,30p' || true
  echo "---------------------------------------"
}

run_inmap 100   /data/newsgroups/n0100   "$RPAR" "$SPLIT_100"
run_inmap 1000  /data/newsgroups/n1000   "$RPAR" "$SPLIT_1000"
run_inmap 5000  /data/newsgroups/n5000   "$RPAR" "$SPLIT_5000"
# run_inmap 10000 /data/newsgroups/n10000 "$RPAR" "$SPLIT_10000"
