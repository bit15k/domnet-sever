# merge_molform_intens.R
# -----------------------------------------------------------------------
# 说明：该脚本由 Python 调度器调用，通过命令行参数接收 9 个外部变量。
# -----------------------------------------------------------------------

args <- commandArgs(trailingOnly = TRUE)

# 确保接收到了完整的 9 个参数
if (length(args) < 9) {
  stop("参数不足：merge_molform_intensity 脚本需要 9 个位置参数。")
}

# 变量映射：完全由 Python 端构建并传入
var_dir_path               <- args[1]  # 输入文件目录
var_output_molform_intens  <- args[2]  # 分子式强度表输出路径
var_output_molform_elem    <- args[3]  # 分子式元素表输出路径
var_output_filtered_dir    <- args[4]  # 去重后样本存储目录
var_group_file             <- args[5]  # 分组文件路径
var_calculate_indices      <- as.logical(args[6]) # 是否计算指数 (逻辑值)
var_output_indices_file    <- args[7]  # 指数结果输出路径
var_output_indices_summary <- args[8]  # 指数统计输出路径
var_output_sample_summary  <- args[9]  # 样本汇总输出路径

# 加载算法包
library(domnet)

# 执行算法
tryCatch({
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
  
  # 打印成功标识
  cat("SUCCESS")
  
}, error = function(e) {
  # 错误捕获
  message("R Runtime Error: ", e$message)
  quit(status = 1)
})