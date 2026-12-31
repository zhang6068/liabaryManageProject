<template>
    <div class="login-container">
        <div class="login-box">
            <h2>图书管理系统</h2>
            <div class="form-item">
                <label>用户名</label>
                <input type="text" placeholder="请输入用户名" v-model="form.username">
            </div>
            <div class="form-item">
                <label>密码</label>
                <input type="password" placeholder="请输入密码" v-model="form.password">
            </div>
            <div class="btn-group">
                <button class="btn-primary" @click="handleLogin">登录</button>
                <button class="btn-default" @click="handleRegister">注册</button>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref } from 'vue';
import { post } from '@/utils/request';
import { useRouter } from 'vue-router';

const router=useRouter()
const form=ref({
    username:'',
    password:''
})

// 登录
async function handleLogin() {
    if(!form.value.username.trim() || !form.value.password.trim()){
        alert("用户名和密码不能为空")
        return
    }
    const res=await post('user/login',form.value)

    // 保存token
    localStorage.setItem('token',res.access_token)
    alert('登录成功')
    router.push('/home/book')
}

// 注册
async function handleRegister() {
    if(!form.value.username.trim() || !form.value.password.trim()){
        alert("用户名和密码不能为空")
        return
    }

    if (form.value.username.length < 3 || form.value.password.length < 6) {
    alert('用户名至少3位，密码至少6位')
    return
  }

    await post('/user/register',form.value)
    alert('注册成功')
}
</script>

<style scoped>
.login-container {
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f0f4f8;
}
.login-box {
  width: 400px;
  padding: 40px 30px;
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.08);
}
.login-box h2 {
  text-align: center;
  color: #5B7C99;
  margin-bottom: 30px;
}
.form-item {
  margin-bottom: 20px;
}
.form-item label {
  display: block;
  margin-bottom: 8px;
  color: #2F3E4F;
  font-size: 14px;
}
.form-item input {
  width: 100%;
  padding: 10px 12px;
  border: 1px solid #C9D3DF;
  border-radius: 6px;
  font-size: 15px;
  box-sizing: border-box;
}
.form-item input:focus {
  outline: none;
  border-color: #708CAA;
}
.btn-group {
  display: flex;
  gap: 15px;
  margin-top: 30px;
}
.btn-group button {
  flex: 1;
  padding: 10px 0;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 15px;
  transition: background 0.2s;
}
.btn-primary {
  background: #5B7C99;
  color: #fff;
}
.btn-primary:hover {
  background: #4A6B86;
}
.btn-default {
  background: #E8EEF4;
  color: #5B7C99;
}
.btn-default:hover {
  background: #DCE5EE;
}
</style>