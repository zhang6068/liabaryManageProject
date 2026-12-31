<!-- 封装弹窗 -->
<template>
    <div class="dialog-mask" v-if="visible">
        <div class="dialog-box">
            <div class="dialog-header"> 
                <span>{{ title }}</span>
                <button @click="handleClose">x</button>
            </div>
            <div class="dialog-body">
                <slot></slot>
            </div>
            <div class="dialog-footer">
                <button @click="handleClose">取消</button>
                <button @click="handleConfirm">确定</button>
            </div>
        </div>
    </div>
</template>

<script setup>
    // import { defineProps,defineEmits } from 'vue';
    const props=defineProps({
        visible:{
            type:Boolean,
            default:false
        },
        title:{
            type:String,
            default:''
        }
    })

    const emits=defineEmits(['close','confirm'])

    function handleClose() {
        emits('close')
    }

    function handleConfirm() {
        emits('confirm')
    }

</script>

<style scoped>
.dialog-mask {
  position: fixed;
  inset: 0;
  background-color: rgba(47, 62, 79, 0.45);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 999;
}

.dialog-box {
  width: 520px;
  background: #fff;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 8px 24px rgba(47, 62, 79, 0.12);
}

.dialog-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 18px 24px;
  border-bottom: 1px solid #E3E9F0;
  background-color: #F4F7FA;
}

.dialog-header span {
  font-size: 17px;
  color: #5B7C99;
  font-weight: 600;
}

.dialog-header button {
  border: none;
  background: none;
  font-size: 24px;
  cursor: pointer;
  color: #8A98A8;
  line-height: 1;
}

.dialog-header button:hover {
  color: #5B7C99;
}

.dialog-body {
  padding: 26px 24px;
}

.dialog-body > div {
  margin-bottom: 20px;
  display: flex;
  align-items: center;
}

.dialog-body label {
  width: 72px;
  font-size: 15px;
  color: #4A5B6F;
}

.dialog-body input {
  flex: 1;
  padding: 9px 12px;
  border: 1px solid #C9D3DF;
  border-radius: 6px;
  font-size: 15px;
  background-color: #fff;
  transition: border-color 0.2s, box-shadow 0.2s;
}

.dialog-body input:focus {
  outline: none;
  border-color: #708CAA;
  box-shadow: 0 0 0 3px rgba(91, 124, 153, 0.12);
}

.dialog-footer {
  padding: 16px 24px;
  text-align: right;
  border-top: 1px solid #E3E9F0;
  background-color: #F4F7FA;
}

.dialog-footer button {
  padding: 8px 22px;
  margin-left: 10px;
  border-radius: 6px;
  cursor: pointer;
  border: 1px solid transparent;
  transition: all 0.2s;
  font-size: 14px;
}

.dialog-footer button:first-child {
  background-color: #E8EEF4;
  color: #5B7C99;
  border-color: #D4DEE8;
}

.dialog-footer button:first-child:hover {
  background-color: #DCE5EE;
}

.dialog-footer button:last-child {
  background-color: #5B7C99;
  color: #fff;
}

.dialog-footer button:last-child:hover {
  background-color: #4A6B86;
}

</style>