import{_ as E,g as b,w as m,C as f,n as h,l as T,s as B,j as F,k as I,o as a,b as _,a as t,q as L,D as R,v as N,d as u,t as c,c as d,F as x,A as k,r as g,B as y}from"./3lh9o3Wf.js";import{_ as U}from"./B0RdrMgn.js";import{_ as j}from"./DV1QwHFt.js";import{w as P}from"./CbLPse67.js";import"./CfDHMump.js";const S={data(){return{units:[],route:F(),pagination:null,page:1,total:0,id:"",search:"",popupDelete:!1,windowStoreInstance:P(),selectedUnit:null,backendURL:B().public.backendURL}},components:{Delete:U},async mounted(){await this.getData(),this.windowStoreInstance.loading=!1},methods:{async exportExcel(){try{const s=String(this.search||"").trim(),e=`${this.backendURL}/api/units/export/data`,l=await fetch(`${e}?search=${encodeURIComponent(s)}`,{method:"GET"});if(!l.ok)throw new Error(`Export gagal: ${l.status}`);const r=await l.blob(),i=globalThis.window.URL.createObjectURL(r),n=globalThis.document.createElement("a");n.href=i,n.download="data_unit.xlsx",globalThis.document.body.appendChild(n),n.click(),n.remove(),globalThis.window.URL.revokeObjectURL(i)}catch(s){console.error("Gagal export Excel:",s),alert("Gagal melakukan export Excel.")}},async getData(s=1,e=this.search){try{const l=String(e||"").trim();this.page=Number(s),this.search=l;const r=await $fetch(`${this.backendURL}/api/units`,{method:"GET",query:{page:this.page,limit:10,search:l}});this.units=r.data??[],this.pagination=r.pagination??null,this.total=r.total??0}catch(l){console.error("Gagal mengambil data unit:",l),l?.status===403&&(T().logout(),await h("/admin/login"))}},async searchFunc(){const s=String(this.search||"").trim();this.page=1,await h({path:"/admin/units/",query:{page:1,search:s||void 0}}),await this.getData(1,s)},async nextPage(s){document.documentElement.scrollTop=0,document.body.scrollTop=0,await h({path:"/admin/units/",query:{page:s,search:this.search||void 0}}),await this.getData(s,this.search)},async openDetail(s){this.selectedUnit=s;const e=document.getElementById("unitDetailModal");if(!e)return;(await f(()=>import("./Bez4BZSk.js"),[],import.meta.url)).Modal.getOrCreateInstance(e).show()},async closeDetail(){const s=document.getElementById("unitDetailModal");s&&(await f(()=>import("./Bez4BZSk.js"),[],import.meta.url)).Modal.getOrCreateInstance(s).hide(),this.selectedUnit=null},getFileUrl(s){return s?s.startsWith("http://")||s.startsWith("https://")?s:`${this.backendURL}${s}`:""},printBarcode(s){if(!s||!s.barcode_image)return;const e=this.getFileUrl(s.barcode_image),l=globalThis.window.open("","_blank","width=600,height=500");if(!l){alert("Popup diblokir browser. Izinkan popup untuk website ini.");return}l.document.write(`

        <!DOCTYPE html>

        <html>

        <head>

          <title>
            Barcode ${s.barcode||""}
          </title>

          <style>

            @page {

              size: 50mm 30mm;

              margin: 0;

            }


            html,
            body {

              margin: 0;

              padding: 0;

              width: 50mm;

              height: 30mm;

            }


            .label {

              width: 50mm;

              height: 30mm;

              display: flex;

              flex-direction: column;

              align-items: center;

              justify-content: center;

              font-family: Arial, sans-serif;

              box-sizing: border-box;

            }


            .barcode {

              max-width: 45mm;

              max-height: 15mm;

              object-fit: contain;

            }


            .barcode-number {

              margin-top: 2mm;

              font-size: 9pt;

              font-weight: bold;

            }


            .info {

              margin-top: 1mm;

              font-size: 7pt;

            }

          </style>

        </head>


        <body>

          <div class="label">

            <img
              class="barcode"
              src="${e}"
              onload="window.print()"
            />


            <div class="barcode-number">

              ${s.barcode||""}

            </div>


            <div class="info">

              ID: ${s.id||""}

            </div>


            <div class="info">

              Berat: ${s.berat??"-"}

            </div>

          </div>

        </body>

        </html>

      `),l.document.close()},deleteFunc(s){this.popupDelete=!0,this.id=s},async deleteInEmitter(){this.popupDelete=!1,globalThis.window.scrollTo(0,0),await this.getData()},switchClose(){this.popupDelete=!1,this.id=""}}},M={class:"row d-flex justify-content-between bd-highlight mb-3"},O={class:"text-white col-xl-8 mt-2"},V={class:"d-flex justify-content-between text-white"},z={class:"col-sm-2 mt-2 text-white"},A={class:"col-sm-2 mt-2 text-white"},G={class:"container-fluid mt-4 text-dark table-container"},q={class:"border rounded-3 overflow-auto"},W={class:"table table-striped mb-0"},K={scope:"row"},H={scope:"row"},Y={class:"text-center"},J=["onClick"],Q=["src"],X={key:1,class:"no-photo"},Z={key:1},$={class:"d-flex gap-2 align-items-center"},tt=["onClick"],et=["onClick"],st={key:0},ot={class:"mt-3 mb-2"},it={"aria-label":"Pencacahan pagination"},nt={key:0,class:"pagination justify-content-left"},at=["disabled"],lt=["onClick"],dt=["disabled"],ct={class:"modal fade",id:"unitDetailModal",tabindex:"-1","aria-labelledby":"unitDetailModalLabel","aria-hidden":"true"},rt={class:"modal-dialog modal-lg modal-dialog-centered"},mt={class:"modal-content"},ut={class:"modal-header"},pt={class:"modal-body"},bt={key:0},ht={class:"row g-4"},_t={class:"col-md-6"},gt={class:"card h-100"},yt={class:"card-body text-center"},wt=["src"],vt={key:1,class:"text-muted py-5"},ft={class:"col-md-6"},xt={class:"card h-100"},kt={class:"card-body text-center"},Ut=["src"],Dt={key:1,class:"text-muted py-5"},Ct={class:"mb-3"},Et={class:"fw-bold"},Tt={key:1},Bt={class:"text-start border-top pt-3"},Ft={class:"mb-2"},It={class:"text-break"},Lt={class:"mb-2"},Rt=["disabled"],Nt={class:"modal-footer"};function jt(s,e,l,r,i,n){const D=U,p=j,C=I;return a(),b(C,{name:"sideadmin"},{default:m(()=>[_(D,{pesan:"mau hapus unit ini ?",url:"units",id:this.id,popup:this.popupDelete,onDeleteInEmitter:n.deleteInEmitter,onToggleClose:n.switchClose},null,8,["id","popup","onDeleteInEmitter","onToggleClose"]),t("div",M,[t("div",O,[t("div",V,[L(t("input",{"onUpdate:modelValue":e[0]||(e[0]=o=>i.search=o),class:"form-control me-2",type:"search",placeholder:"Cari barcode","aria-label":"Search",onKeyup:e[1]||(e[1]=R((...o)=>n.searchFunc&&n.searchFunc(...o),["enter"]))},null,544),[[N,i.search]]),t("button",{onClick:e[2]||(e[2]=(...o)=>n.searchFunc&&n.searchFunc(...o)),class:"btn btn-outline-success",type:"button"}," Search ")])]),t("div",z,[t("button",{type:"button",class:"btn btn-success btn-lg mb-2",onClick:e[3]||(e[3]=(...o)=>n.exportExcel&&n.exportExcel(...o))}," 📊 Export Excel ")]),t("div",A,[_(p,{to:"/admin/units/upload_unit",class:"btn btn-lg btn-primary text-white"},{default:m(()=>[...e[9]||(e[9]=[u(" + New Unit ",-1)])]),_:1})])]),t("div",G,[t("h3",null," Total Units: "+c(i.total),1),t("div",q,[t("table",W,[e[13]||(e[13]=t("thead",null,[t("tr",null,[t("th",{scope:"col"}," No "),t("th",{scope:"col"}," dibuat tanggal "),t("th",{scope:"col",class:"text-center"}," Foto "),t("th",{scope:"col"}," Berat "),t("th",{scope:"col"}," Barcode "),t("th",{scope:"col"}," Aksi ")])],-1)),t("tbody",null,[(a(!0),d(x,null,k(i.units,(o,w)=>(a(),d("tr",{key:o.id},[t("th",K,c((i.page-1)*10+w+1),1),t("th",H,c(o.createdAt),1),t("td",Y,[o.foto?(a(),d("div",{key:0,class:"photo-wrapper",onClick:v=>n.openDetail(o)},[t("img",{src:n.getFileUrl(o.foto),alt:"Foto Unit",class:"table-photo"},null,8,Q)],8,J)):(a(),d("div",X,[...e[10]||(e[10]=[t("span",{class:"text-muted"}," Tidak ada foto ",-1)])]))]),t("td",null,c(o.berat??"-"),1),t("td",null,[o?.barcode?(a(),b(p,{key:0,to:`/admin/units/detail_pencacahan_unit_${o.barcode}`},{default:m(()=>[u(c(o.barcode),1)]),_:2},1032,["to"])):(a(),d("span",Z," - "))]),t("td",null,[t("div",$,[t("button",{onClick:v=>n.openDetail(o),type:"button",class:"btn btn-sm btn-success text-white"}," Detail ",8,tt),_(p,{to:`/admin/projects/edit_unit_${o.id}`,class:"btn btn-sm btn-primary text-white"},{default:m(()=>[...e[11]||(e[11]=[u(" Edit ",-1)])]),_:1},8,["to"]),t("button",{onClick:v=>n.deleteFunc(o.id),type:"button",class:"btn btn-sm btn-danger text-white"}," Hapus ",8,et)])])]))),128)),i.units.length===0?(a(),d("tr",st,[...e[12]||(e[12]=[t("td",{colspan:"5",class:"text-center py-4"}," Tidak ada data unit. ",-1)])])):g("",!0)])])]),t("div",ot,[t("nav",it,[i.pagination?(a(),d("ul",nt,[t("li",{class:y(["page-item",{disabled:!i.pagination.prev}])},[t("button",{type:"button",class:"page-link",disabled:!i.pagination.prev,onClick:e[4]||(e[4]=o=>n.nextPage(i.pagination.prev))}," Previous ",8,at)],2),(a(!0),d(x,null,k(i.pagination.nums,o=>(a(),d("li",{key:o,class:y(["page-item",{active:Number(o)===Number(i.page)}])},[t("button",{type:"button",class:"page-link",onClick:w=>n.nextPage(o)},c(o),9,lt)],2))),128)),t("li",{class:y(["page-item",{disabled:!i.pagination.next}])},[t("button",{type:"button",class:"page-link",disabled:!i.pagination.next,onClick:e[5]||(e[5]=o=>n.nextPage(i.pagination.next))}," Next ",8,dt)],2)])):g("",!0)])])]),t("div",ct,[t("div",rt,[t("div",mt,[t("div",ut,[e[14]||(e[14]=t("h5",{class:"modal-title",id:"unitDetailModalLabel"}," Detail Unit ",-1)),t("button",{type:"button",class:"btn-close",onClick:e[6]||(e[6]=(...o)=>n.closeDetail&&n.closeDetail(...o))})]),t("div",pt,[i.selectedUnit?(a(),d("div",bt,[t("div",ht,[t("div",_t,[t("div",gt,[e[16]||(e[16]=t("div",{class:"card-header"}," Foto Unit ",-1)),t("div",yt,[i.selectedUnit.foto?(a(),d("img",{key:0,src:n.getFileUrl(i.selectedUnit.foto),alt:"Foto Unit",class:"img-fluid rounded",style:{"max-height":"300px",width:"100%","object-fit":"contain"}},null,8,wt)):(a(),d("div",vt,[...e[15]||(e[15]=[t("div",{class:"mb-2"}," Belum ada foto ",-1),t("span",{class:"small"}," Silakan upload foto pada halaman edit unit. ",-1)])]))])])]),t("div",ft,[t("div",xt,[e[19]||(e[19]=t("div",{class:"card-header"}," Barcode ",-1)),t("div",kt,[i.selectedUnit.barcode_image?(a(),d("img",{key:0,src:n.getFileUrl(i.selectedUnit.barcode_image),alt:"Barcode",class:"img-fluid mb-3",style:{"max-height":"160px",width:"100%","object-fit":"contain"}},null,8,Ut)):(a(),d("div",Dt," Barcode tidak tersedia ")),t("div",Ct,[t("div",Et,[i.selectedUnit?.barcode?(a(),b(p,{key:0,to:`/admin/units/detail_pencacahan_unit_${i.selectedUnit.barcode}`},{default:m(()=>[u(c(i.selectedUnit.barcode),1)]),_:1},8,["to"])):(a(),d("span",Tt," - "))])]),t("div",Bt,[t("div",Ft,[e[17]||(e[17]=t("strong",null," ID: ",-1)),t("span",It,c(i.selectedUnit.id),1)]),t("div",Lt,[e[18]||(e[18]=t("strong",null," Berat: ",-1)),u(" "+c(i.selectedUnit.berat??"-"),1)])]),t("button",{type:"button",class:"btn btn-primary mt-3",onClick:e[7]||(e[7]=o=>n.printBarcode(i.selectedUnit)),disabled:!i.selectedUnit.barcode_image}," Cetak Barcode ",8,Rt)])])])])])):g("",!0)]),t("div",Nt,[t("button",{type:"button",class:"btn btn-secondary",onClick:e[8]||(e[8]=(...o)=>n.closeDetail&&n.closeDetail(...o))}," Tutup ")])])])])]),_:1})}const zt=E(S,[["render",jt],["__scopeId","data-v-8225f5c8"]]);export{zt as default};
