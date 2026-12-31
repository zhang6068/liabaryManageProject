
const BASE_URL='/api'
/**
 * 核心请求函数：统一解析响应、错误处理 
 * @param {string} url 接口路径
 * @param {object} options 请求配置
 */
async function request(url,options={}) {
    const token=localStorage.getItem('token')
    const headers={
        'Content-Type':'application/json',
        ...options.headers
    }
    if(token){
        headers['Authorization']=`Bearer ${token}`
    }

    try{
        // const response=await fetch(BASE_URL+url,{
        //     headers:{
        //         'Content-Type':'application/json',//默认
        //         ...options.headers //headers新值就覆盖
        //     },
        //     ...options  //methods/body
        // })
    const response = await fetch(BASE_URL + url, {
      headers,
      ...options //除了headers，其他值自动填充
    })

    // 解析后端返回的标准格式{code,message,data}
    const result=await response.json()

    // 业务成功：直接返回data部分
    if(result.code===200){
        return result.data
    }else{
        if(result.code===401){
            localStorage.removeItem('token')
            window.location.href='/#login'
        }
        // 业务失败：抛出错误信息，统一弹窗提示
        throw new Error(result.message||'请求失败')
    }
    }catch(err){
        // 统一错误提示：网络错误、业务错误
        alert(err.message||'网络异常，请稍后重试')
        // 继续抛出错误，让页面可以做后续逻辑
        throw err 
    }
}

/**
 * GET请求：自动拼接查询参数
 */
export function get(url,params={}) {
    const queryStr=new URLSearchParams(params).toString()
    const fullUrl=queryStr? `${url}?${queryStr}` :url
    return request(fullUrl,{method:'GET'})
}

/**
 * POST请求 
 */
export function post(url,data={}) {
    return request(url,{
        method:"POST",
        body:JSON.stringify(data)
    })
}

/**
 * PUT请求
 */
export function put(url,data={}) {
    return request(url,{
        method:"PUT",
        body:JSON.stringify(data)
    })
}

/**
 * DELETE请求
 */
export function del(url) {
    return request(url,{method:"DELETE"})
}