# merge_and_diversity.R
# -----------------------------------------------------------------------
# 说明：该脚本集成了分子式合并与多样性分析。
# 接收 10 个由 Python 构建的完整路径/参数变量。
# -----------------------------------------------------------------------

args <- commandArgs(trailingOnly = TRUE)

# 确保接收到了完整的 10 个参数
if (length(args) < 10) {
  stop("参数不足：该脚本需要 10 个位置参数。")
}

# 变量映射
var_dir_path               <- args[1]   # 输入目录
var_output_molform_intens  <- args[2]   # 分子式强度表路径
var_output_molform_elem    <- args[3]   # 分子式元素表路径
var_output_filtered_dir    <- args[4]   # 去重样本目录
var_group_file             <- args[5]   # 分组文件路径
var_calculate_indices      <- as.logical(args[6]) # 是否计算指数
var_output_indices_file    <- args[7]   # 指数结果路径
var_output_indices_summary <- args[8]   # 指数统计路径
var_output_sample_summary  <- args[9]   # 样本汇总路径
var_diversity_output_dir   <- args[10]  # 多样性分析输出目录

library(domnet)

tryCatch({
  # 步骤 A：合并数据
  merge_result <- merge_molform_intensity(
    dir_path                    = var_dir_path,
    output_molform_intensity    = var_output_molform_intens,
    output_molform_elements     = var_output_molform_elem,
    output_filtered_samples_dir = var_output_filtered_dir,
    group_file                  = var_group_file,
    calculate_indices           = var_calculate_indices,
    output_indices_file         = var_output_indices_file,
    output_indices_summary      = var_output_indices_summary,
    output_sample_summary       = var_output_sample_summary
  )
  
  # 步骤 B：基于上一步的结果进行多样性分析
  diversity_res <- dom_diversity(
    merged_result = merge_result,
    output_dir    = var_diversity_output_dir
  )
  
  cat("SUCCESS")
  
}, error = function(e) {
  message("R Runtime Error (Merge & Diversity): ", e$message)
  quit(status = 1)
})