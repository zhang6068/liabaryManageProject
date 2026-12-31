<template>
    <div class="container">
        <!-- <div class="header">
            <h2>图书管理系统</h2>
             <button class="logout-btn" @click="handleLogout">退出登录</button>
        </div> -->

        <!-- 搜索框 -->
         <div class="search-bar">
            <input type="text" placeholder="请输入你想搜索的书名..." v-model="urlParams.keyword" @keydown.enter="search">
            <button @click="urlParams.keyword=''">x</button>
            <button @click="search">查询</button>
            <button @click="openAddDialog">新增书目</button>

            <div class="filter-wrap">
              <select name="filterWord" id="filterWord" v-model="urlParams.cate">
                <option value="">全部分类</option>
                <option :value="item.category" v-for="item in categoryList" :key="item.id">{{ item.category }}</option>
              </select>
            </div>
         </div>
         

        <!-- 表单 -->
         <div class="table-box">
           <table border="1" cellpadding="6" cellspacing="0">
                <thead>
                    <tr>
                        <th>序号</th>
                        <th>书名</th>
                        <th>作者</th>
                        <th>价格</th>
                        <th>分类</th>
                        <th>操作</th>
                    </tr>
                </thead>
                <tbody >
                    <tr v-for="(item,index) in booksList" :key="item.id">
                        <td>{{ index+1+(urlParams.page-1)*urlParams.pagesize }}</td>
                        <td>{{ item.title }}</td>
                        <td>{{ item.author }}</td>
                        <td>{{ item.price }}</td>
                        <td>{{ item.category }}</td>
                        <td>
                            <button @click="openEditDialog(item)">编辑</button>
                            <button @click="del(item)">删除</button>
                        </td>
                    </tr>
                </tbody>
           </table>

           <!-- 导航 -->
           <div class="pagination">
                <span>第{{ urlParams.page }}页/共{{totalPage}}页</span>
                <button :disabled="urlParams.page===1" @click="urlParams.page--">上一页</button>
              
                <span
                  v-for="num in showPageList"
                  :key="num"
                  @click="num !== '...' && (urlParams.page = num)"
                  :class="{active: urlParams.page === num}"
                >
                  {{ num }}
                </span>
            
                <button :disabled="urlParams.page===totalPage" @click="urlParams.page++">下一页</button>
           </div>

            <!-- 弹窗 -->
           <MyDialog :visible="dialogVisible"
                :title="isEdit?'编辑图书':'新增图书'"
                @close="dialogVisible=false"
                @confirm="submitForm"
                >
                
                <div>
                    <label for="name">书名：</label>
                    <input type="text" v-model="form.title" id="name">
                </div>
                <div>
                    <label for="author">作者：</label>
                    <input type="text" v-model="form.author" id="author">
                </div>
                <div>
                    <label for="price">价格：</label>
                    <input type="number" v-model="form.price" id="price">
                </div>
                <div>
                    <label for="category">分类：</label>
                    <input type="text" v-model="form.category">
                    <select name="category" id="category" v-model="form.category" >
                      <option value="">请选择分类</option>
                      <option :value="item.category" v-for="item in categoryList" :key="item.id">{{ item.category}}</option>
                    </select>
                </div>
           </MyDialog>
         </div>

    </div>
</template>

<script setup>
import { computed, onMounted, ref, watch } from 'vue'; 
import MyDialog from '../components/MyDialog.vue';
import {get,post,put,del as requestDel} from '../utils/request'
import { useRouter } from 'vue-router'; 

const router=useRouter()
const booksList=ref([])
const totalPage=ref(null)
const loading=ref(false)

// 所有分类
const categoryList=ref([])
//弹窗
const dialogVisible=ref(false)
const isEdit=ref(false)

const form=ref({
    id:null,
    title:'',
    author:'',
    price:0,
    category:''
})

const urlParams=ref({
  keyword:'',
  cate:'',
  page:1,
  pagesize:7
})


function handleLogout() {
    if(!confirm('确定要退出？')) return
    localStorage.removeItem('token')
    router.push('/login')
}

// 加载列表
async function getList() {
  loading.value=true
  try{
    const params={
    keyword:urlParams.value.keyword,
    category:urlParams.value.cate,
    page:urlParams.value.page,
    page_size:urlParams.value.pagesize
  }
    const res=await get('book/query1',params)
    booksList.value=res.data
    totalPage.value=res.totalpage
  }
  finally{
    loading.value=false
  }
}


//获取所有分类列表
async function getCategoryList() {
    const res=await get('book/get_category')
    categoryList.value=res
}


 
// 打开新增弹窗
function openAddDialog() {
    isEdit.value=false
    // 重置
    form.value={title:'',author:'',price:0,category:''}
    dialogVisible.value=true
}

//打开编辑弹窗
function openEditDialog(item) {
    isEdit.value=true
    // 回填原有数据
    form.value={...item}
    dialogVisible.value=true
}

async function del(item) {
    if (!confirm('确定删除？')) return
    await requestDel(`/book/del/${item.id}`)
    getList()
}

function validateForm() {
  const data = form.value
  // 书名校验
  if (!data.title.trim()) {
    alert('书名不能为空')
    return false
  }
  if (data.title.length > 50) {
    alert('书名不能超过50个字符')
    return false
  }
  
  // 作者校验
  if (!data.author.trim()) {
    alert('作者不能为空')
    return false
  }
  if (data.author.length > 50) {
    alert('作者不能超过50个字符')
    return false
  }
  
  // 价格校验
  if (data.price < 0 || data.price === '') {
    alert('价格不能为负数，且必须填写')
    return false
  }
  
  // 分类校验
  if (!data.category.trim()) {
    alert('请选择分类')
    return false
  }
  if (data.category.length > 10) {
    alert('分类不能超过10个字符')
    return false
  }
  return true
}

async function submitForm() {
    if(!validateForm()){
        return
    }
    if(isEdit.value){
        // 编辑 PUT
        await put('/book/edit',form.value)
    }else{
        // 新增 POST
        await post('/book/create',form.value)
    }
    dialogVisible.value=false
    getList()
}

function search(){
  getList()
  urlParams.value.page=1 
}

watch(()=>urlParams.value.page,()=>{
  getList()
})

watch(()=>urlParams.value.cate,()=>{
  getList()
  urlParams.value.page=1
})

watch(()=>urlParams.value.keyword,(newWord)=>{
  const key=newWord.trim()
  if(!key) {
    // 搜索清空=>加载列表
    getList()
  }
  // 只要变化了，就执行
  urlParams.value.page=1
})

watch(()=>totalPage.value,()=>{
  if(urlParams.value.page>totalPage.value){
    urlParams.value.page=totalPage.value
  }
})

const showPageList = computed(() => {
  const current = urlParams.value.page
  const total = totalPage.value
  const arr = []
  const around = 2
  const showCount = around * 2 + 1 // 固定展示5个连续页码

  if (total <= showCount) {
    // 总数少于等于5，全部展示
    for (let i = 1; i <= total; i++) {
      arr.push(i)
    }
  } else {
    // 靠前：current <= showCount （1~5都走头部）
    if (current <= showCount) {
      for (let i = 1; i <= showCount; i++) {
        arr.push(i)
      }
      arr.push('...')
      arr.push(total)
    }
    // 靠后：current > total - showCount （最后5页）
    else if (current > total - showCount) {
      arr.push(1)
      arr.push('...')
      for (let i = total - showCount + 1; i <= total; i++) {
        arr.push(i)
      }
    }
    // 中间区域
    else {
      arr.push(1)
      arr.push('...')
      let start = current - around
      let end = current + around
      for (let i = start; i <= end; i++) {
        arr.push(i)
      }
      arr.push('...')
      arr.push(total)
    }
  }
  return arr
})

// 页面加载立刻获取数据
onMounted(()=>getList())
onMounted(()=>getCategoryList())
</script>

<style scoped>
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}
.logout-btn {
  padding: 8px 16px;
  border: 1px solid #C9D3DF;
  background: #fff;
  color: #5B7C99;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
}
.logout-btn:hover {
  background: #E8EEF4;
}

.container {
  width: 1100px;
  margin: 48px auto;
  font-family: "Microsoft Yahei", sans-serif;
  color: #2F3E4F;
}

h2 {
  text-align: center;
  color: #5B7C99;
  margin-bottom: 24px;
  font-size: 26px;
  font-weight: 600;
}
.filter-wrap{
  display:flex;
  align-items:center;
  gap:0px;
}

.search-bar {
  margin-bottom: 20px;
  display: flex;
  align-items: center;
  gap: 10px;
}
.search-bar select#filterWord {
  padding: 8px 12px;
  border: 1px solid #C9D3DF;
  border-radius: 6px;
  font-size: 15px;
  color: #5B7C99;
  background: #fff;
  outline: none;
  cursor: pointer;
}
.search-bar select#filterWord:focus {
  border-color: #708CAA;
  box-shadow: 0 0 0 3px rgba(91, 124, 153, 0.12);
}
.search-bar label[for="filterWord"] {
  color: #2F3E4F;
  font-size: 15px;
  margin-right: 6px;
}
.search-bar input {
  box-sizing: border-box;
  width: 340px;
  padding: 9px 12px;
  border: 1px solid #C9D3DF;
  border-radius: 6px;
  font-size: 15px;
  background-color: #fff;
  transition: border-color 0.2s, box-shadow 0.2s;
}

.search-bar input:focus {
  outline: none;
  border-color: #708CAA;
  box-shadow: 0 0 0 3px rgba(91, 124, 153, 0.12);
}

.search-bar button {
  padding: 9px 18px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  transition: all 0.2s;
  border: 1px solid transparent;
}

.search-bar button:nth-child(2) {
  background-color: #E8EEF4;
  color: #5B7C99;
  border-color: #D4DEE8;
}

.search-bar button:nth-child(2):hover {
  background-color: #DCE5EE;
}

.search-bar button:nth-child(3),
.search-bar button:nth-child(4) {
  background-color: #5B7C99;
  color: #ffffff;
}

.search-bar button:nth-child(3):hover,
.search-bar button:nth-child(4):hover {
  background-color: #4A6B86;
}

.table-box table {
  width: 100%;
  border-collapse: collapse;
  font-size: 15px;
  background: #fff;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 10px rgba(47, 62, 79, 0.06);
}

.table-box th,
.table-box td {
  padding: 13px 10px;
  text-align: center;
  border: 1px solid #E3E9F0;
}

.table-box th {
  background-color: #E8EEF4;
  color: #5B7C99;
  font-weight: 600;
}

.table-box tbody tr:hover {
  background-color: #F4F7FA;
}

.table-box td button {
  padding: 5px 12px;
  border-radius: 4px;
  cursor: pointer;
  margin: 0 4px;
  border: 1px solid transparent;
  transition: all 0.2s;
}

.table-box td button:first-child {
  background-color: #E8EEF4;
  color: #5B7C99;
}

.table-box td button:first-child:hover {
  background-color: #5B7C99;
  color: #fff;
}

.table-box td button:last-child {
  background-color: #FBECEC;
  color: #C05555;
}

.table-box td button:last-child:hover {
  background-color: #C05555;
  color: #fff;
}

.pagination {
  margin-top: 22px;
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 10px;
}

.pagination button {
  padding: 8px 16px;
  border-radius: 6px;
  border: 1px solid #C9D3DF;
  background-color: #fff;
  color: #5B7C99;
  cursor: pointer;
  transition: all 0.2s;
  font-size:14px;
}

.pagination button:hover:not(:disabled) {
  background-color: #5B7C99;
  color: #fff;
  border-color: #5B7C99;
}

.pagination button:disabled {
  background-color: #EEF1F5;
  color: #9EADBE;
  cursor: not-allowed;
  border-color: #E3E9F0;
}

.pagination > span:first-of-type {
  font-size: 15px;
  color: #4A5B6F;
  margin:0 8px;
}

/* 页码数字按钮 */
.pagination span:not(:first-of-type) {
  display:inline-flex;
  align-items:center;
  justify-content:center;
  width:34px;
  height:34px;
  border-radius:6px;
  border:1px solid #C9D3DF;
  cursor:pointer;
  color:#5B7C99;
  font-size:14px;
  transition: all 0.2s;
}
.pagination span:not(:first-of-type):hover {
  background-color:#E8EEF4;
}
/* 当前激活页码高亮 */
.pagination span.active {
  background-color:#5B7C99;
  color:#fff;
  border-color:#5B7C99;
}




</style>