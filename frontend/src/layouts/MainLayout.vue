<template>
    <div class="layout">
        <aside class="sidebar">
            <div class="log">图书管理系统</div>
            <div class="menu">
                <div class="menu-item">
                    数据看板
                </div>
                <div class="menu-item"
                :class="{active:$route.path==='/home/book'}"
                @click="$router.push('/home/book')">
                    图书管理
                </div>
                <div class="menu-item"
                :class="{active:$route.path==='/home/category'}"
                @click="$router.push('/home/category')">
                    分类管理
                </div>
                <div class="menu-item">
                    借阅管理
                </div>
                <div class="menu-item">
                    用户管理
                </div>
            </div>
            <div class="footer">
                <button class="logout-btn" @click="handleLogout">退出登录</button>
            </div>
        </aside>
        <div class="main-content">
          <router-view></router-view>
        </div>
    </div>
</template>
<script setup>

import { useRouter } from 'vue-router'
const router = useRouter()

function handleLogout() {
  if (!confirm('确定退出登录？')) return
  localStorage.removeItem('token')
  router.push('/login')
}
</script>

<style scoped>
.layout {
  display: flex;
  height: 100vh;
}
.sidebar {
  width: 220px;
  background: #2F3E4F;
  color: #fff;
  display: flex;
  flex-direction: column;
}
.logo {
  height: 60px;
  line-height: 60px;
  text-align: center;
  font-size: 18px;
  font-weight: 600;
  border-bottom: 1px solid #3d4f63;
}
.menu {
  flex: 1;
  padding-top: 20px;
}
.menu-item {
  height: 48px;
  line-height: 48px;
  padding: 0 24px;
  cursor: pointer;
  transition: background 0.2s;
}
.menu-item:hover {
  background: #3d4f63;
}
.menu-item.active {
  background: #5B7C99;
}
.footer {
  padding: 20px;
  border-top: 1px solid #3d4f63;
}
.logout-btn {
  width: 100%;
  padding: 8px 0;
  border: 1px solid #5B7C99;
  background: transparent;
  color: #fff;
  border-radius: 6px;
  cursor: pointer;
}
.logout-btn:hover {
  background: #5B7C99;
}
.main-content {
  flex: 1;
  overflow-y: auto;
  padding: 30px;
  background: #f0f4f8;
}
</style>