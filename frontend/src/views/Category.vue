<template>
  <div class="container">
    <h2>分类管理</h2>
    <div class="toolbar">
      <button class="btn-primary" @click="openAddDialog">新增分类</button>
    </div>
    <div class="table-box">
      <table border="1" cellpadding="6" cellspacing="0">
        <thead>
          <tr>
            <th>序号</th>
            <th>分类名称</th>
            <th>描述</th>
            <th>图书数量</th>
            <th>状态</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(item, index) in categoryList" :key="item.id">
            <td>{{ index + 1 }}</td>
            <td>{{ item.category }}</td>
            <td>{{ item.des }}</td>
            <td>{{ item.sum }}</td>
            <td>{{ item.status ? '启用' : '停用'}}</td>
            <td>
              <button class="btn-edit"  @click="openEditDialog(item)">编辑</button>
              <button class="btn-delete" @click="delCategory(item)">删除</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
    <!-- 弹窗 -->
    <MyDialog 
      :visible="dialogVisible"
      :title="isEdit?'编辑分类':'新增分类'"
      @close="dialogVisible=false"
      @confirm="submitForm"
    >
      <div class="form-item">
        <label>分类名称：</label>
        <input type="text" v-model="form.category" maxlength="10">
      </div>
      <div class="form-item">
        <label>详情：</label>
        <input type="text" v-model="form.des" maxlength="20">
      </div>
      <div class="form-item">
        <label>数量：</label>
        <input type="number" v-model.number="form.sum" min="0">
      </div>
      <div class="form-item">
        <label>状态：</label>
        <input type="checkbox" v-model="form.status">
        <span>{{ form.status ? '启用' : '禁用' }}</span>
      </div>
    </MyDialog>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import MyDialog from '../components/MyDialog.vue'
import { get, post, put, del } from '../utils/request'
const categoryList = ref([])
const dialogVisible = ref(false)
const isEdit = ref(false)
const form = ref({
  id: null,
  category: '',
  des:'',
  sum:0,
  status:true
})
// 获取分类列表
async function getList() {
  const res = await get('/book/get_category')
  categoryList.value = res
}
// 打开新增弹窗 完整重置所有字段
function openAddDialog() {
  isEdit.value = false
  form.value = { 
    category: '',
    des:'',
    sum:0,
    status:true
  }
  dialogVisible.value = true
}
// 打开编辑弹窗
function openEditDialog(item) {
  isEdit.value = true
  form.value = { ...item }
  dialogVisible.value = true
}
function validateForm() {
  const data = form.value
  // 类别名称校验
  if (!data.category?.trim()) {
    alert('类别名称不能为空')
    return false
  }
  if (data.category.length > 10) {
    alert('类别名称不能超过10个字符')
    return false
  }
  
  // 详情校验
  if (!data.des?.trim()) {
    alert('详情不能为空')
    return false
  }
  if (data.des.length > 20) {
    alert('详情不能超过20个字符')
    return false
  }
  
  // 数量校验
  if(data.sum === '' || data.sum === null || data.sum < 0){
    alert('数量不能为负数，且必须填写')
    return false
  }

  // status现在是布尔值，只能true/false
  if(typeof data.status !== 'boolean'){
    alert('状态数据格式不对')
    return false
  }
  return true
}
// 提交
async function submitForm() {
  if (!validateForm()) {
    return
  }
  if (isEdit.value) {
    await put('/book/edit_cate', form.value)
  } else {
    await post('/book/add_cate', [form.value])
  }
  dialogVisible.value = false
  getList()
}
// 删除
async function delCategory(item) {
  if (!confirm(`确定删除分类「${item.category}」？`)) return
  await del(`/book/del_cate/${item.id}`)
  getList()
}
onMounted(() => {
  getList()
})
</script>
<style scoped>
.container {
  width: 700px;
  margin: 0 auto;
}
h2 {
  color: #2F3E4F;
  margin-bottom: 20px;
}
.toolbar {
  margin-bottom: 16px;
}
.btn-primary {
  padding: 8px 18px;
  background: #5B7C99;
  color: #fff;
  border: none;
  border-radius: 6px;
  cursor: pointer;
}
.btn-primary:hover {
  background: #4A6B86;
}
.table-box table {
  width: 100%;
  border-collapse: collapse;
  background: #fff;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 10px rgba(47, 62, 79, 0.06);
}
.table-box th, .table-box td {
  padding: 12px;
  text-align: center;
  border: 1px solid #E3E9F0;
}
.table-box th {
  background: #E8EEF4;
  color: #5B7C99;
}
.btn-edit, .btn-delete {
  padding: 4px 10px;
  border-radius: 4px;
  cursor: pointer;
  margin: 0 4px;
  border: 1px solid transparent;
}
.btn-edit {
  background: #E8EEF4;
  color: #5B7C99;
}
.btn-edit:hover {
  background: #5B7C99;
  color: #fff;
}
.btn-delete {
  background: #FBECEC;
  color: #C05555;
}
.btn-delete:hover {
  background: #C05555;
  color: #fff;
}
.form-item {
  margin-bottom: 16px;
}
.form-item label {
  display: inline-block;
  width: 80px;
}
.form-item input {
  width: 220px;
  padding: 6px 10px;
  border: 1px solid #C9D3DF;
  border-radius: 4px;
}
</style>
